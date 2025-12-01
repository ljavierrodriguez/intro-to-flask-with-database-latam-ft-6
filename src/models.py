from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Task(db.Model):
    __tablename__ = 'todos'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200), nullable=True)
    completed = db.Column(db.Boolean, default=False)

    def serialize(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }   
        
    # Agregar el objeto a la tabla
    def save(self):
        db.session.add(self)
        db.session.commit()
    
    # Modificar el objeto en la tabla
    def update(self):
        db.session.commit()
    
    # Eliminar el objeto de la tabla
    def delete(self):
        db.session.delete(self)
        db.session.commit()