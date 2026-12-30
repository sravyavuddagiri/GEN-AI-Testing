class parent:
  def helloc(self):
    print("hello from parent")
class child(parent):
  def hellop(self):
    print("hello from child")
ch=child()
ch.helloc()
ch.hellop()