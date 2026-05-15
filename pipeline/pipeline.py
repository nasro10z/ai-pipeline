from pipeline import step
import operations as ops
from decorators import logging_execution
from config import pipeline_config

class Pipeline:
    def __init__(self, config):
        self.config = config
        self.steps = []


    def build(self, pipeline_config):
        self.steps = [step.Step(step_conf["operation"], step_conf["params"]) for step_conf in pipeline_config["steps"]]


    @logging_execution
    def execute(self, dataframe):
        for step in self.steps:
            dataframe = step.execute(dataframe)
        return dataframe
    