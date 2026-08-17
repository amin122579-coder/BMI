
#inthe name of god

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class bmi_app(App):

    def build(self):
        Window.clearcolor=(1, 0.5, 0, 1)
        Window.size=(360, 640)
        box = BoxLayout(
            orientation = "vertical",
            spacing = 5,
            padding = 20
        )
        self.weight =TextInput(
            text = "",
            multiline = False,
            font_size = 30
        )
        self.height = TextInput(
            text = "",
            multiline = False,
            font_size = 30
        )
        btn = Button(
            text = "result",
            font_size = 30
        )
        btn.bind(on_press=self.multiply)
        self.result = Label(
            text = "0",
            font_size = 40
        )

        #add
        box.add_widget(Label(text="enter weight", font_size = 20))
        box.add_widget(self.weight)
        box.add_widget(Label(text="enter height", font_size = 20))
        box.add_widget(self.height)
        box.add_widget(btn)
        box.add_widget(self.result)
        return box

    def multiply(self, *arg):
        try:

            weight = float(self.weight.text)
            height = float(self.height.text)

            result = weight / (height * height)
            result = round(result, 2)
            if 1 <= result <= 18.5:
                d = "Underweight"
                
            elif 18.5 < result <= 24.9:
                d  = "normal"
            elif 25 <= result <= 29.9:
                d = "Overweight"
            elif 30 <= result <= 34.9:
                d = "fat"
            elif 35 < result:
                d = "sooooooo fat"
            else:
                d = "error"
            result = str(result)
            self.result.text = (f"{result} {d}")
            self.result.color = (0,1,0,1)
        except ValueError:
            self.result.text = ("enter number")
            self.result.color = (1, 0 , 0, 1)
        except ZeroDivisionError:
            self.result.text = ("your number is zero error ")
            self.result.color = (1, 0 , 0, 1)
        except Exception as e:
            self.result.text = (e)
            self.result.color = (1, 0 , 0, 1)


if __name__ == "__main__":
    bmi_app().run()


