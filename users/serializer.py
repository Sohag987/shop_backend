from rest_framework.serializers import ModelSerializer, SerializerMethodField
from .models import MyCustomUser,Address 

class userSerializer(ModelSerializer):
    class Meta:
        model = MyCustomUser 
        fields = ['id', 'email', 'first_name', 'last_name', 'phone', 'picture', 'password']
        extra_kwargs = {
            'password': {'write_only': True},
        }
        read_only_fields = ['id']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = MyCustomUser.objects.create_user(password=password, **validated_data)
        return user
    

class userUpdateSerializer(ModelSerializer):
    addresses = SerializerMethodField()

    class Meta:
        model = MyCustomUser
        fields = ['email', 'first_name', 'last_name', 'phone', 'picture', 'password', 'addresses']
        read_only_fields = ['email']
        extra_kwargs = {
            'password': {'write_only': True, 'required': False}
        }

    def get_addresses(self, obj):
        return addressSerializer(obj.addresses.all(), many=True).data

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class addressSerializer(ModelSerializer):
    user = userSerializer(read_only=True)
    class Meta:
        model = Address 
        fields = '__all__'
        extra_kwargs = {
            'user': {'read_only': True},
            'slug': {'read_only': True}
        }

    def create(self, validated_data):
        return Address.objects.create(**validated_data) 
    
