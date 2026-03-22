from typing import Any 
from mods_base import hook, build_mod,get_pc
from unrealsdk.hooks import Type, Block
from unrealsdk.unreal import BoundFunction, UObject, WrappedStruct 
from unrealsdk import make_struct,find_all
from random import randint

count = 0

@hook("/Game/PlayerCharacters/Gravitar/ActionSkillsSM/Terminal2/Scripts/DroneScript_Grav_Terminal_SunSpot.DroneScript_Grav_Terminal_SunSpot_C:Spawning__OnStateEnabled", Type.POST)
def MySpawning__OnStateEnabled(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction):
    global count
    count = 0

@hook("/Game/PlayerCharacters/Gravitar/ActionSkillsSM/Terminal2/Scripts/DroneScript_Grav_Terminal_SunSpot.DroneScript_Grav_Terminal_SunSpot_C:GbxActorScriptEvt__OnDroneTargetReachedBP", Type.POST)
def HideDroneEffects(obj: UObject, args: WrappedStruct, ret: Any, func: BoundFunction):
    global count
    if count < 10:
        count += 1
        pc = get_pc()
        for drone in find_all("OakDrone"):
                if not str(drone.MovementTargetPtr) == "None" and not str(pc.OakCharacter) in str(drone.MovementTargetPtr):
                    drone.GbxDestroyActor(True)
                else:
                    drone.SetActorHiddenInGame(True)

        for comp in find_all("NiagaraComponent"):
            if "NS_Terminal_Dome" in str(comp):
                comp.SetHiddenInGame(True, True)
            
            if "NS_TerminalCore_Friendly" in str(comp):
                comp.SetHiddenInGame(True, True)

build_mod()
