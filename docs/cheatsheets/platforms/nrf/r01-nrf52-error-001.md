---
title: "nRF52 错误码速查表：BLE 广播/连接失败 / HCI error（nRF52840-DK (PCA10056)）"
description: "nRF52 错误码速查表：BLE 广播/连接失败 / HCI error；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# nRF52 错误码速查表：BLE 广播/连接失败 / HCI error（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：错误码（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BLE 广播/连接失败 / HCI error**：可能原因：协议栈配置/时钟 LFCLK/天线/广播参数/连接间隔/内存；排查与修复：确认 `CONFIG_BT` 与协议栈配置；LFCLK 32.768kHz 正常；广播数据长度/名称；用 nRF Connect 手机 App 扫描；查看 HCI 日志/RTT；边界/易误判：nRF5340 BLE 控制器运行在网络核，需正确构建/烧录 cpunet 固件；nRF54 需匹配 NCS 版本。
2. **nrfjprog ERROR: Could not connect to the debug probe / No debuggers found** — 触发条件：调试器驱动/权限/USB 线/板载调试器固件/目标未供电；处理步骤：检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；`nrfutil device list` 或 `nrfjprog --ids` 查设备；注意：DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线；先保留原始日志/错误码再修改。
3. **EasyDMA 缓冲区数据错误/越界**：原因缓冲区位于栈/被释放/未对齐/长度超限/缓存；修复使用 static/全局或在生命周期内保持的 RAM 缓冲区；检查 MAXCNT/地址对齐；等待 END 事件/回调后再复用；避免 DMA 期间修改缓冲；边界条件/易错：nRF EasyDMA 要求 RAM 地址/长度约束；Zephyr 驱动管理缓冲区时不要绕过 API 直接改；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **nfc: init failed / NFCT 无响应**：可能原因：NFC 引脚/天线匹配/未使能 NFCT/线圈断开；排查与修复：确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试；边界/易误判：使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS。
5. **west flash: Timeout / Failed to flash / verify failed** — 触发条件：调试器连接/目标锁定/固件过大/多核地址/DFU/供电；处理步骤：检查 `nrfjprog --recover`；确认 merged.hex 与地址；nRF5340 双核均需烧录/合并；降低 SWD 速度；检查供电与线材；注意：nRF5340 应用核/网络核分开烧录时需分别指定 `--domain`/构建 target；merged.hex 包含两核；先保留原始日志/错误码再修改。
6. **west: error: board 'nrf52840dk' not found / board target 错误**：原因 NCS/Zephyr 版本要求新 board target 格式（nrf52840dk/nrf52840）或 board 名拼写错；修复 `west boards | grep nrf` 查准确 target；nRF5340 需 `nrf5340dk/nrf5340/cpuapp` 或 cpunet；检查 NCS 版本与文档；边界条件/易错：旧教程只有 nrf52840dk，NCS v2.7+ 需要 SoC 后缀；nRF54L15 为 nrf54l15dk/nrf54l15/cpuapp；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **devicetree error / undefined node / pin conflict**：可能原因：设备树 overlay 语法/节点引用错误/pinctrl 引脚冲突/board dts 不匹配；排查与修复：检查 overlay 的 `&i2c0` 等 phandle 与 `status = "okay"`；运行 `west build -t menuconfig` 或查看 `build/zephyr/zephyr.dts`/warning；核对 pinctrl 引脚不重复；边界/易误判：同一引脚被两个外设使用会在构建或运行时冲突；nRF53 应用核/网络核设备树分开。
8. **编译时报 Python/CMake/west 依赖错误** — 触发条件：venv 未激活/工具链版本/子模块未更新/PATH 污染；处理步骤：使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；`west update`；检查 `west --version` 与 `cmake`/ninja 路径；清理 build/pristine 重试；注意：系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本；先保留原始日志/错误码再修改。
9. **UARTE 收不到数据/乱码**：原因引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置；修复确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND；边界条件/易错：nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **SPIM/SPIS 无时钟/数据错位**：可能原因：PSEL 引脚/CS 控制/模式/频率/EasyDMA 长度/多从机冲突；排查与修复：检查设备树 pinctrl 与 CS 引脚；确认 SPIM 配置与从设备 CPOL/CPHA；降低频率；用逻辑分析仪抓 SCK/MOSI/CS；检查 RXD/TXD 缓冲与长度；边界/易误判：nRF SPIM 硬件管理 CS；多从机需额外 GPIO CS 或 SPIS 模式；DK 上引脚可能复用。
11. **DFU/OTA 更新失败** — 触发条件：签名密钥/MCUboot 分区/固件格式/APPROTECT/DFU 传输；处理步骤：确认 MCUboot 分区表与签名密钥；使用 `west sign`/`nrfutil dfu` 正确生成包；串口/BLE DFU 传输；检查日志与版本/回滚；注意：APPROTECT/安全启动会影响 DFU；nRF53 双核固件需一起更新（如适用）；先保留原始日志/错误码再修改。
12. **功耗过高（睡眠电流 mA 级而非 µA）**：原因调试器连接/未进入 System OFF/LFCLK 未配置/外设未关/引脚悬空/DC-DC 配置；修复断开调试器/使用 PPK2 供电测量；确认代码进入睡眠；关闭未用外设/时钟与引脚；配置 LFCLK；检查 DK 上 LED/跳帽/外设漏电；边界条件/易错：DK 板载调试器/LED/串口芯片本身耗电，测芯片功耗需隔离/用 PPK2；System ON idle 与 System OFF 差异大；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| BLE 广播/连接失败 / HCI error | 协议栈配置/时钟 LFCLK/天线/广播参数/连接间隔/内存 | 确认 'CONFIG_BT' 与协议栈配置；LFCLK 32.768kHz 正常；广播数据长度/名称；用 nRF Connect 手机 App 扫描；查看 HCI 日志/RTT | nRF5340 BLE 控制器运行在网络核，需正确构建/烧录 cpunet 固件；nRF54 需匹配 NCS 版本 |
| nrfjprog ERROR: Could not connect to the debug probe / No debuggers found | 调试器驱动/权限/USB 线/板载调试器固件/目标未供电 | 检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；'nrfutil device list' 或 'nrfjprog --ids' 查设备 | DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线 |
| EasyDMA 缓冲区数据错误/越界 | 缓冲区位于栈/被释放/未对齐/长度超限/缓存 | 使用 static/全局或在生命周期内保持的 RAM 缓冲区；检查 MAXCNT/地址对齐；等待 END 事件/回调后再复用；避免 DMA 期间修改缓冲 | nRF EasyDMA 要求 RAM 地址/长度约束；Zephyr 驱动管理缓冲区时不要绕过 API 直接改 |
| nfc: init failed / NFCT 无响应 | NFC 引脚/天线匹配/未使能 NFCT/线圈断开 | 确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试 | 使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS |
| west flash: Timeout / Failed to flash / verify failed | 调试器连接/目标锁定/固件过大/多核地址/DFU/供电 | 检查 'nrfjprog --recover'；确认 merged.hex 与地址；nRF5340 双核均需烧录/合并；降低 SWD 速度；检查供电与线材 | nRF5340 应用核/网络核分开烧录时需分别指定 '--domain'/构建 target；merged.hex 包含两核 |
| west: error: board 'nrf52840dk' not found / board target 错误 | NCS/Zephyr 版本要求新 board target 格式（nrf52840dk/nrf52840）或 board 名拼写错 | 'west boards \| grep nrf' 查准确 target；nRF5340 需 'nrf5340dk/nrf5340/cpuapp' 或 cpunet；检查 NCS 版本与文档 | 旧教程只有 nrf52840dk，NCS v2.7+ 需要 SoC 后缀；nRF54L15 为 nrf54l15dk/nrf54l15/cpuapp |

## 命令 / 代码片段

```c
/* nRF52 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：BLE 广播/连接失败 / HCI error；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本表用于 nRF52 的「BLE 广播/连接失败 / HCI error」核对：先确认供电/共地与 nRF52840-DK (PCA10056) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：nRF5340 BLE 控制器运行在网络核，需正确构建/烧录 cpunet 固件；nRF54 需匹配 NCS 版本。
- 边界条件：检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；`nrfutil device list` 或 `nrfjprog --ids` 查设备。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「BLE 广播/连接失败 / HCI error」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BLE 广播/连接失败 / HCI error」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- nRF52 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-nrf52-error-006](./r01-nrf52-error-006.md)

---

**上一篇**：[nRF52 API 对照速查表：Timer/定时任务（nRF52-DK (PCA10040)](./r01-nrf52-api-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 错误码速查表：编译时报 Python/CMake/west 依赖错误（nRF5284](./r01-nrf52-error-002.md)
