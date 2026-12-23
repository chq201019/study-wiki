---
title: "跨平台工具链命令错误码速查表：程序不运行/反复复位（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令错误码速查表：程序不运行/反复复位（跨平台）；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 跨平台工具链命令错误码速查表：程序不运行/反复复位（跨平台）（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：错误码（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **程序不运行/反复复位（跨平台）**：可能原因：看门狗默认开启（MSP430/AVR/ESP32/STM32 IWDG）/启动模式 strapping/BOOT/BOOTSEL/复位电路/电源跌落/时钟起振失败；排查与修复：停狗/配置看门狗；检查 BOOT/strapping/复位脚电平；测供电与去振铃；看启动日志/复位原因寄存器；最小点灯程序验证；边界/易误判：不同平台复位源/启动日志不同：ESP32 看 rst/boot 日志，STM32 查 RCC_CSR/SCB_CFSR，MSP430 查 SYSRSTIV，AVR 查 MCUSR。
2. **ADC 读数异常（跨平台）** — 触发条件：参考电压/量程/衰减/通道配置/输入阻抗/采样时间/未使能模拟输入/输入超限/电源噪声；处理步骤：核对 ADC 参考与满量程；配置引脚模拟模式/衰减/PGA；增加采样时间/RC 滤波/运放缓冲；输入限幅保护；多次平均/校准；注意：BBB 1.8V 上限、AVR 5V、3.3V 平台 3.3V；5V 信号接 3.3V ADC 可能损坏；内部参考精度有限；先保留原始日志/错误码再修改。
3. **中断风暴/CPU 占用 100%**：原因外设中断标志未清/边沿抖动/中断优先级/电平触发持续/ISR 过长；修复在 ISR 中清中断标志并记录原因；按键/编码器硬件 RC 消抖；必要时禁用/轮询；逻辑分析仪/GPIO 翻转测 ISR 时长；RTOS 检查优先级；边界条件/易错：电平触发中断在清源前会反复进入；GPIO 中断标志/共享中断需读状态寄存器；Linux 中断线程化/软中断；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **启动/复位循环（跨平台）**：可能原因：设备反复重启/无法进入应用：看门狗/电源跌落/复位电路/启动配置/看门狗/崩溃/安全启动失败；排查与修复：查复位原因寄存器/启动日志/复位源（MCUSR/SYSRSTIV/RCC_CSR/ESP rst reason/VTWARE）；检查供电、BOOT/strapping、看门狗、固件体积/校验、启动配置；边界/易误判：MSP430/AVR 默认看门狗、STM32 IWDG/BOOT0、ESP32 分区表/Flash、RP2040 Flash/UF2、8051 选项/复位脚。
5. **I2C 地址冲突/设备不响应** — 触发条件：多个从机同地址/地址配置脚/模块兼容芯片/扫描能见但读写失败；处理步骤：读取模块原理图确认地址配置（A0/A1/AD0）；用 i2cdetect/扫描；确认寄存器/上电时序/复位；分离总线或使用 I2C mux（TCA9548A）；注意：某些模块标注地址与实际芯片不同（兼容芯片）；同型号多模块默认同地址；电平/上拉影响扫描结果；先保留原始日志/错误码再修改。
6. **工具链/环境配置错误**：原因 PATH/工具链版本/虚拟环境/依赖缺失/权限/编码/换行符；修复固定 SDK/工具链版本并记录；使用容器/venv/官方安装器；检查 `--version` 与支持列表；清理 build/pristine 重建；查看首个 error/log；边界条件/易错：ESP-IDF/STM32CubeIDE/NCS/Vivado 等环境脚本未 source；Windows 路径/中文/权限；CI 复现；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **网络/无线连接失败（跨平台）**：可能原因：射频/天线/供电/协议栈配置/SSID 密码/信道/证书/防火墙/驱动；排查与修复：先用最小示例/扫描确认射频与驱动；查看错误码/日志；确认天线连接与供电去耦；检查协议/安全配置；缩短距离/换信道测试；检查防火墙/路由；边界/易误判：ESP32 Wi-Fi/BLE/802.15.4 共存、nRF BLE 协议核、Linux Wi-Fi 驱动/firmware、以太网 PHY 链路；不同平台日志位置不同。
8. **地址/偏移/链接脚本错误** — 触发条件：程序跑飞/启动失败/烧录后不运行：链接地址、分区偏移、向量表偏移、bin 烧录地址错误；处理步骤：核对链接脚本/Flash 起始地址/分区表/向量表 VTOR/镜像偏移；比较 .map/.elf 段地址与烧录参数；用调试器读复位向量；注意：ESP32 bootloader/分区偏移随芯片/配置变化；STM32 bin 需指定 0x08000000 等；AVR/8051 代码空间/选项；先保留原始日志/错误码再修改。
9. **HardFault/崩溃/跑飞（跨平台）**：原因栈溢出/野指针/数组越界/中断优先级/时钟/Flash latency/Cache/链接脚本/函数指针/看门狗；修复启用调试符号/断言/栈高水位/ASan（如支持）；查 fault 寄存器/backtrace（GDB/addr2line）；检查栈大小与堆；确认链接脚本/向量表/Cache 配置；边界条件/易错：Cortex-M 查 SCB->CFSR/HFSR/MMFAR/BFAR；RISC-V 查 mcause/mtval；AVR/8051 查栈/内存覆盖；Linux 查 dmesg/core dump；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **LCD/屏幕无显示/花屏（跨平台）**：可能原因：接线/初始化序列/背光/SPI 模式/分辨率/偏移/供电/电平；排查与修复：确认 3.3V 供电/背光；核对 SCL/SDA/MOSI/SCK/CS/DC/RST 接线；确认驱动芯片与分辨率/偏移/旋转；降低 SPI 时钟；用已知示例验证屏幕；逻辑分析仪抓初始化命令；边界/易误判：ST7789/ILI9341 初始化序列不同；5V 逻辑屏与 3.3V MCU 电平；CS/RST 上拉/电阻。
11. **无线认证/射频/天线问题** — 触发条件：Wi-Fi/BLE/LoRa/NFC 距离短/无法连接/认证失败：天线未接/匹配网络/净空/供电/射频参数；处理步骤：检查天线连接器/PCB 天线净空/匹配网络；3.3V 电源去耦与峰值电流；确认频段/功率/协议参数符合法规；用频谱仪/官方测试工具验证；参考原厂参考设计；注意：天线必须接好再发射（LoRa/PA 尤其）；金属外壳/电池遮挡；不同地区频段/功率限制；认证需预测试；先保留原始日志/错误码再修改。
12. **栈溢出/RTOS 任务栈不足**：原因 HardFault/随机崩溃/变量被改写：局部大数组、深递归、任务栈过小、中断栈；修复增大栈/使用 static/堆/PSRAM；查看栈高水位/MPU/保护；减少递归与大局部数组；开启栈保护/canary；边界条件/易错：MSP430/AVR/8051 RAM 极小更易溢出；RTOS 中每个任务独立栈；中断嵌套也占栈；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| 程序不运行/反复复位（跨平台） | 看门狗默认开启（MSP430/AVR/ESP32/STM32 IWDG）/启动模式 strapping/BOOT/BOOTSEL/复位电路/电源跌落/时钟起振失败 | 停狗/配置看门狗；检查 BOOT/strapping/复位脚电平；测供电与去振铃；看启动日志/复位原因寄存器；最小点灯程序验证 | 不同平台复位源/启动日志不同：ESP32 看 rst/boot 日志，STM32 查 RCC_CSR/SCB_CFSR，MSP430 查 SYSRSTIV，AVR 查 MCUSR |
| ADC 读数异常（跨平台） | 参考电压/量程/衰减/通道配置/输入阻抗/采样时间/未使能模拟输入/输入超限/电源噪声 | 核对 ADC 参考与满量程；配置引脚模拟模式/衰减/PGA；增加采样时间/RC 滤波/运放缓冲；输入限幅保护；多次平均/校准 | BBB 1.8V 上限、AVR 5V、3.3V 平台 3.3V；5V 信号接 3.3V ADC 可能损坏；内部参考精度有限 |
| 中断风暴/CPU 占用 100% | 外设中断标志未清/边沿抖动/中断优先级/电平触发持续/ISR 过长 | 在 ISR 中清中断标志并记录原因；按键/编码器硬件 RC 消抖；必要时禁用/轮询；逻辑分析仪/GPIO 翻转测 ISR 时长；RTOS 检查优先级 | 电平触发中断在清源前会反复进入；GPIO 中断标志/共享中断需读状态寄存器；Linux 中断线程化/软中断 |
| 启动/复位循环（跨平台） | 设备反复重启/无法进入应用：看门狗/电源跌落/复位电路/启动配置/看门狗/崩溃/安全启动失败 | 查复位原因寄存器/启动日志/复位源（MCUSR/SYSRSTIV/RCC_CSR/ESP rst reason/VTWARE）；检查供电、BOOT/strapping、看门狗、固件体积/校验、启动配置 | MSP430/AVR 默认看门狗、STM32 IWDG/BOOT0、ESP32 分区表/Flash、RP2040 Flash/UF2、8051 选项/复位脚 |
| I2C 地址冲突/设备不响应 | 多个从机同地址/地址配置脚/模块兼容芯片/扫描能见但读写失败 | 读取模块原理图确认地址配置（A0/A1/AD0）；用 i2cdetect/扫描；确认寄存器/上电时序/复位；分离总线或使用 I2C mux（TCA9548A） | 某些模块标注地址与实际芯片不同（兼容芯片）；同型号多模块默认同地址；电平/上拉影响扫描结果 |
| 工具链/环境配置错误 | PATH/工具链版本/虚拟环境/依赖缺失/权限/编码/换行符 | 固定 SDK/工具链版本并记录；使用容器/venv/官方安装器；检查 '--version' 与支持列表；清理 build/pristine 重建；查看首个 error/log | ESP-IDF/STM32CubeIDE/NCS/Vivado 等环境脚本未 source；Windows 路径/中文/权限；CI 复现 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：程序不运行/反复复位（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台工具链命令的「程序不运行/反复复位（跨平台）」检查单：硬件上先查 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：不同平台复位源/启动日志不同：ESP32 看 rst/boot 日志，STM32 查 RCC_CSR/SCB_CFSR，MSP430 查 SYSRSTIV，AVR 查 MCUSR。
- 边界条件：核对 ADC 参考与满量程；配置引脚模拟模式/衰减/PGA；增加采样时间/RC 滤波/运放缓冲；输入限幅保护；多次平均/校准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「程序不运行/反复复位（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「程序不运行/反复复位（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-cross-toolchain-error-002](./r01-cross-toolchain-error-002.md)

---

**上一篇**：[跨平台工具链命令错误码速查表：烧录器/调试器不支持芯片（ESP-IDF / STM32Cube](./r01-cross-toolchain-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令外设/寄存器速查表：跨平台 DMA（ESP-IDF / STM32CubeID](./r01-cross-toolchain-periph-001.md)
