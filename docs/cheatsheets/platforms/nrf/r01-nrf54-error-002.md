---
title: "nRF54 错误码速查表：DFU/OTA 更新失败（nRF54L15）"
description: "nRF54 错误码速查表：DFU/OTA 更新失败；适用 nRF54L15 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# nRF54 错误码速查表：DFU/OTA 更新失败（nRF54L15）

> **适用型号/版本**：nRF54（代表型号：nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：错误码（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DFU/OTA 更新失败**：可能原因：签名密钥/MCUboot 分区/固件格式/APPROTECT/DFU 传输；排查与修复：确认 MCUboot 分区表与签名密钥；使用 `west sign`/`nrfutil dfu` 正确生成包；串口/BLE DFU 传输；检查日志与版本/回滚；边界/易误判：APPROTECT/安全启动会影响 DFU；nRF53 双核固件需一起更新（如适用）。
2. **UARTE 收不到数据/乱码** — 触发条件：引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置；处理步骤：确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND；注意：nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建；先保留原始日志/错误码再修改。
3. **RTC/TIMER 中断不触发/周期不对**：原因时钟源未启动/预分频/CC 值/PPI 连接/中断使能/LFCLK 源精度；修复确认 LFCLK 启动并稳定；计算 RTC 预分频（32768Hz）；检查 CC 与 INTENSET；PPI 配置 EEP/EEP；清事件/中断标志；边界条件/易错：RTC 需要 LFCLK；TIMER 使用 PCLK 睡眠停止；低功耗定时用 RTC；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **west: error: board 'nrf52840dk' not found / board target 错误**：可能原因：NCS/Zephyr 版本要求新 board target 格式（nrf52840dk/nrf52840）或 board 名拼写错；排查与修复：`west boards | grep nrf` 查准确 target；nRF5340 需 `nrf5340dk/nrf5340/cpuapp` 或 cpunet；检查 NCS 版本与文档；边界/易误判：旧教程只有 nrf52840dk，NCS v2.7+ 需要 SoC 后缀；nRF54L15 为 nrf54l15dk/nrf54l15/cpuapp。
5. **nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device** — 触发条件：APPROTECT 启用/调试接口保护/芯片型号/探针不支持；处理步骤：执行 `nrfjprog --recover`（会擦除设备并解除 APPROTECT）；确认 `-f NRF52/NRF53` 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本；注意：量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据；先保留原始日志/错误码再修改。
6. **编译时报 Python/CMake/west 依赖错误**：原因 venv 未激活/工具链版本/子模块未更新/PATH 污染；修复使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；`west update`；检查 `west --version` 与 `cmake`/ninja 路径；清理 build/pristine 重试；边界条件/易错：系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **SPIM/SPIS 无时钟/数据错位**：可能原因：PSEL 引脚/CS 控制/模式/频率/EasyDMA 长度/多从机冲突；排查与修复：检查设备树 pinctrl 与 CS 引脚；确认 SPIM 配置与从设备 CPOL/CPHA；降低频率；用逻辑分析仪抓 SCK/MOSI/CS；检查 RXD/TXD 缓冲与长度；边界/易误判：nRF SPIM 硬件管理 CS；多从机需额外 GPIO CS 或 SPIS 模式；DK 上引脚可能复用。
8. **EasyDMA 缓冲区数据错误/越界** — 触发条件：缓冲区位于栈/被释放/未对齐/长度超限/缓存；处理步骤：使用 static/全局或在生命周期内保持的 RAM 缓冲区；检查 MAXCNT/地址对齐；等待 END 事件/回调后再复用；避免 DMA 期间修改缓冲；注意：nRF EasyDMA 要求 RAM 地址/长度约束；Zephyr 驱动管理缓冲区时不要绕过 API 直接改；先保留原始日志/错误码再修改。
9. **HardFault / M33 fault on nRF53/nRF54**：原因 TrustZone/安全属性/非法访问/栈溢出/未初始化时钟/APPROTECT；修复查 fault 状态寄存器与 backtrace；确认安全/非安全分区与外设权限；检查栈大小；用 GDB/J-Link；确认固件/板卡 target 正确；边界条件/易错：TrustZone 配置错误会导致外设访问 fault；nRF53 跨核共享内存/IPC 配置需正确；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **nrfjprog ERROR: Could not connect to the debug probe / No debuggers found**：可能原因：调试器驱动/权限/USB 线/板载调试器固件/目标未供电；排查与修复：检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；`nrfutil device list` 或 `nrfjprog --ids` 查设备；边界/易误判：DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线。
11. **devicetree error / undefined node / pin conflict** — 触发条件：设备树 overlay 语法/节点引用错误/pinctrl 引脚冲突/board dts 不匹配；处理步骤：检查 overlay 的 `&i2c0` 等 phandle 与 `status = "okay"`；运行 `west build -t menuconfig` 或查看 `build/zephyr/zephyr.dts`/warning；核对 pinctrl 引脚不重复；注意：同一引脚被两个外设使用会在构建或运行时冲突；nRF53 应用核/网络核设备树分开；先保留原始日志/错误码再修改。
12. **west flash: Timeout / Failed to flash / verify failed**：原因调试器连接/目标锁定/固件过大/多核地址/DFU/供电；修复检查 `nrfjprog --recover`；确认 merged.hex 与地址；nRF5340 双核均需烧录/合并；降低 SWD 速度；检查供电与线材；边界条件/易错：nRF5340 应用核/网络核分开烧录时需分别指定 `--domain`/构建 target；merged.hex 包含两核；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| DFU/OTA 更新失败 | 签名密钥/MCUboot 分区/固件格式/APPROTECT/DFU 传输 | 确认 MCUboot 分区表与签名密钥；使用 'west sign'/'nrfutil dfu' 正确生成包；串口/BLE DFU 传输；检查日志与版本/回滚 | APPROTECT/安全启动会影响 DFU；nRF53 双核固件需一起更新（如适用） |
| UARTE 收不到数据/乱码 | 引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置 | 确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND | nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建 |
| RTC/TIMER 中断不触发/周期不对 | 时钟源未启动/预分频/CC 值/PPI 连接/中断使能/LFCLK 源精度 | 确认 LFCLK 启动并稳定；计算 RTC 预分频（32768Hz）；检查 CC 与 INTENSET；PPI 配置 EEP/EEP；清事件/中断标志 | RTC 需要 LFCLK；TIMER 使用 PCLK 睡眠停止；低功耗定时用 RTC |
| west: error: board 'nrf52840dk' not found / board target 错误 | NCS/Zephyr 版本要求新 board target 格式（nrf52840dk/nrf52840）或 board 名拼写错 | 'west boards \| grep nrf' 查准确 target；nRF5340 需 'nrf5340dk/nrf5340/cpuapp' 或 cpunet；检查 NCS 版本与文档 | 旧教程只有 nrf52840dk，NCS v2.7+ 需要 SoC 后缀；nRF54L15 为 nrf54l15dk/nrf54l15/cpuapp |
| nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device | APPROTECT 启用/调试接口保护/芯片型号/探针不支持 | 执行 'nrfjprog --recover'（会擦除设备并解除 APPROTECT）；确认 '-f NRF52/NRF53' 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本 | 量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据 |
| 编译时报 Python/CMake/west 依赖错误 | venv 未激活/工具链版本/子模块未更新/PATH 污染 | 使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；'west update'；检查 'west --version' 与 'cmake'/ninja 路径；清理 build/pristine 重试 | 系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本 |

## 命令 / 代码片段

```c
/* nRF54 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：DFU/OTA 更新失败；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF54 的「DFU/OTA 更新失败」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF54L15 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：APPROTECT/安全启动会影响 DFU；nRF53 双核固件需一起更新（如适用）。
- 边界条件：确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「DFU/OTA 更新失败」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DFU/OTA 更新失败」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- nRF54 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-nrf54-error-004](./r01-nrf54-error-004.md)

---

**上一篇**：[nRF54 错误码速查表：west flash: Timeout / Failed to fl…](./r01-nrf54-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 错误码速查表：Guru Meditation / Zephyr fatal err…](./r01-nrf54-error-003.md)
