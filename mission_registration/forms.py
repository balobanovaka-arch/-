from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional

class RegistrationForm(FlaskForm):
    first_name = StringField('Имя', validators=[DataRequired(), Length(max=50)])
    last_name = StringField('Фамилия', validators=[DataRequired(), Length(max=50)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=100)])
    password = PasswordField('Пароль', validators=[DataRequired(), Length(min=6, max=20)])
    confirm_password = PasswordField('Подтвердите пароль', 
                                     validators=[DataRequired(), EqualTo('password')])
    age = IntegerField('Возраст', validators=[Optional()])
    address = StringField('Адрес', validators=[Optional(), Length(max=100)])
    module = IntegerField('Модуль', validators=[Optional()])
    city_from = StringField('Родной город', validators=[Optional(), Length(max=100)])
    submit = SubmitField('Зарегистрироваться')