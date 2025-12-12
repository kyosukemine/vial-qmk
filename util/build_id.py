import random


def main():
    # BUILD_IDはVIA/VialのEEPROM有効性チェックに使用される
    # ユーザーはconfig.hでVIA_FIRMWARE_BUILD_IDを定義することで固定値を使用できる
    # 定義されていない場合はランダム値が生成され、ビルドのたびにキーマップがリセットされる
    print("#ifndef VIA_FIRMWARE_BUILD_ID")
    print("#define BUILD_ID ((uint32_t)0x{:08X})".format(random.randrange(0, 2 ** 24 - 1)))
    print("#else")
    print("#define BUILD_ID ((uint32_t)VIA_FIRMWARE_BUILD_ID)")
    print("#endif")


if __name__ == "__main__":
    main()
