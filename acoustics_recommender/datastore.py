"""
Data storage and retrieval for acoustic properties and models.

This module provides a simple in-memory data store for acoustic properties and models.
It uses dictionaries to store the data, with keys being model or property names,
and values being their corresponding descriptions or parameters.

Classes:
    AcousticProperties: A dictionary of acoustic properties.
    Models: A dictionary of acoustic models.
"""

class AcousticProperties(dict):
    """A dictionary of acoustic properties."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._validate()

    def _validate(self):
        for key in self:
            if not isinstance(key, str) or ' ' in key:
                raise ValueError(f"Invalid property name: {key}")

class Models(dict):
    """A dictionary of acoustic models."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._validate()

    def _validate(self):
        for key in self:
            if not isinstance(key, str) or ' ' in key:
                raise ValueError(f"Invalid model name: {key}")

class DataStore:
    """A simple data store for acoustic properties and models."""

    def __init__(self):
        self.acoustic_properties = AcousticProperties()
        self.models = Models()

    def add_acoustic_property(self, name, description):
        """
        Add an acoustic property to the data store.

        Args:
            name (str): The name of the property.
            description (str): A brief description of the property.
        """
        self.acoustic_properties[name] = description

    def get_acoustic_property(self, name):
        """
        Get the description of an acoustic property from the data store.

        Args:
            name (str): The name of the property.

        Returns:
            str: The description of the property.
        """
        return self.acoustic_properties.get(name)

    def add_model(self, name, parameters):
        """
        Add an acoustic model to the data store.

        Args:
            name (str): The name of the model.
            parameters (dict): A dictionary of model parameters.
        """
        self.models[name] = parameters

    def get_model_parameters(self, name):
        """
        Get the parameters of an acoustic model from the data store.

        Args:
            name (str): The name of the model.

        Returns:
            dict: The parameters of the model.
        """
        return self.models.get(name)
