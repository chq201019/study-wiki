---
title: "nRF5340 错误码速查表：Guru Meditation / Zephyr fatal err…（nRF5340 SoC (QKAA)）"
description: "nRF5340 错误码速查表：Guru Meditation / Zephyr fatal err…；适用 nRF5340 SoC (QKAA) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC (QKAA) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# nRF5340 错误码速查表：Guru Meditation / Zephyr fatal err…（nRF5340 SoC (QKAA)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 SoC (QKAA)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC (QKAA)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：错误码（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Guru Meditation / Zephyr fatal error / Kernel panic**：可能原因：空指针/栈溢出/未初始化设备/断言/内存越界/ISR 错误；排查与修复：查看串口/RTT 日志与 backtrace；增大栈 `CONFIG_MAIN_STACK_SIZE`；检查设备树外设状态与驱动返回值；启用 ASan/logger；用 GDB 定位；边界/易误判：Zephyr 日志级别/后端需配置（RTT/UART）；设备树节点 disabled 会导致 API 返回 -ENODEV。
2. **SAADC 读数为 0/异常** — 触发条件：通道引脚未配置/PSEL 错/未启用/输入超范围/参考设置/缓冲区问题；处理步骤：检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压；注意：nRF52/53/54 SAADC 寄存器/通道配置不同；EasyDMA 缓冲区需常驻 RAM；先保留原始日志/错误码再修改。
3. **nfc: init failed / NFCT 无响应**：原因 NFC 引脚/天线匹配/未使能 NFCT/线圈断开；修复确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试；边界条件/易错：使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **BLE 广播/连接失败 / HCI error**：可能原因：协议栈配置/时钟 LFCLK/天线/广播参数/连接间隔/内存；排查与修复：确认 `CONFIG_BT` 与协议栈配置；LFCLK 32.768kHz 正常；广播数据长度/名称；用 nRF Connect 手机 App 扫描；查看 HCI 日志/RTT；边界/易误判：nRF5340 BLE 控制器运行在网络核，需正确构建/烧录 cpunet 固件；nRF54 需匹配 NCS 版本。
5. **SPIM/SPIS 无时钟/数据错位** — 触发条件：PSEL 引脚/CS 控制/模式/频率/EasyDMA 长度/多从机冲突；处理步骤：检查设备树 pinctrl 与 CS 引脚；确认 SPIM 配置与从设备 CPOL/CPHA；降低频率；用逻辑分析仪抓 SCK/MOSI/CS；检查 RXD/TXD 缓冲与长度；注意：nRF SPIM 硬件管理 CS；多从机需额外 GPIO CS 或 SPIS 模式；DK 上引脚可能复用；先保留原始日志/错误码再修改。
6. **编译时报 Python/CMake/west 依赖错误**：原因 venv 未激活/工具链版本/子模块未更新/PATH 污染；修复使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；`west update`；检查 `west --version` 与 `cmake`/ninja 路径；清理 build/pristine 重试；边界条件/易错：系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **TWIM error -5 (EIO) / I2C NACK / 通信失败**：可能原因：从机地址错/接线/上拉缺失/引脚映射错/设备未上电；排查与修复：确认 SDA/SCL 4.7kΩ 上拉到 3.3V；核对设备树 pinctrl 引脚与 DK 实际接线；用逻辑分析仪；扫描 I2C 地址；确认外设供电与共地；边界/易误判：nRF DK 上 TWI 默认引脚可能被其他外设/按键占用；TWIM 引脚可重映射。
8. **nRF5340 只跑应用核/网络核未烧录** — 触发条件：只 build/flash cpuapp，未烧 cpunet；网络核固件不匹配/未合并；处理步骤：分别构建/烧录 cpuapp 与 cpunet；使用合并 hex/DFU 包；检查 IPC/共享内存配置；`west flash` 目标正确；注意：nRF5340 双核固件需匹配；网络核未运行时 BLE/802.15.4 不可用；APPROTECT 恢复双核；先保留原始日志/错误码再修改。
9. **Zephyr 设备树改了不生效 / 外设 probe 失败**：原因 overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突；修复确认 overlay 文件名与 `-DEXTRA_DTC_OVERLAY_FILE`/`CONFIG_DTC_OVERLAY` 配置；查看 `build/zephyr/zephyr.dts` 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误；边界条件/易错：NCS 版本/board 变体影响默认 devicetree；`west build --pristine` 清除缓存；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **RTC/TIMER 中断不触发/周期不对**：可能原因：时钟源未启动/预分频/CC 值/PPI 连接/中断使能/LFCLK 源精度；排查与修复：确认 LFCLK 启动并稳定；计算 RTC 预分频（32768Hz）；检查 CC 与 INTENSET；PPI 配置 EEP/EEP；清事件/中断标志；边界/易误判：RTC 需要 LFCLK；TIMER 使用 PCLK 睡眠停止；低功耗定时用 RTC。
11. **DFU/OTA 更新失败** — 触发条件：签名密钥/MCUboot 分区/固件格式/APPROTECT/DFU 传输；处理步骤：确认 MCUboot 分区表与签名密钥；使用 `west sign`/`nrfutil dfu` 正确生成包；串口/BLE DFU 传输；检查日志与版本/回滚；注意：APPROTECT/安全启动会影响 DFU；nRF53 双核固件需一起更新（如适用）；先保留原始日志/错误码再修改。
12. **nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device**：原因 APPROTECT 启用/调试接口保护/芯片型号/探针不支持；修复执行 `nrfjprog --recover`（会擦除设备并解除 APPROTECT）；确认 `-f NRF52/NRF53` 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本；边界条件/易错：量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Guru Meditation / Zephyr fatal error / Kernel panic | 空指针/栈溢出/未初始化设备/断言/内存越界/ISR 错误 | 查看串口/RTT 日志与 backtrace；增大栈 'CONFIG_MAIN_STACK_SIZE'；检查设备树外设状态与驱动返回值；启用 ASan/logger；用 GDB 定位 | Zephyr 日志级别/后端需配置（RTT/UART）；设备树节点 disabled 会导致 API 返回 -ENODEV |
| SAADC 读数为 0/异常 | 通道引脚未配置/PSEL 错/未启用/输入超范围/参考设置/缓冲区问题 | 检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压 | nRF52/53/54 SAADC 寄存器/通道配置不同；EasyDMA 缓冲区需常驻 RAM |
| nfc: init failed / NFCT 无响应 | NFC 引脚/天线匹配/未使能 NFCT/线圈断开 | 确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试 | 使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS |
| BLE 广播/连接失败 / HCI error | 协议栈配置/时钟 LFCLK/天线/广播参数/连接间隔/内存 | 确认 'CONFIG_BT' 与协议栈配置；LFCLK 32.768kHz 正常；广播数据长度/名称；用 nRF Connect 手机 App 扫描；查看 HCI 日志/RTT | nRF5340 BLE 控制器运行在网络核，需正确构建/烧录 cpunet 固件；nRF54 需匹配 NCS 版本 |
| SPIM/SPIS 无时钟/数据错位 | PSEL 引脚/CS 控制/模式/频率/EasyDMA 长度/多从机冲突 | 检查设备树 pinctrl 与 CS 引脚；确认 SPIM 配置与从设备 CPOL/CPHA；降低频率；用逻辑分析仪抓 SCK/MOSI/CS；检查 RXD/TXD 缓冲与长度 | nRF SPIM 硬件管理 CS；多从机需额外 GPIO CS 或 SPIS 模式；DK 上引脚可能复用 |
| 编译时报 Python/CMake/west 依赖错误 | venv 未激活/工具链版本/子模块未更新/PATH 污染 | 使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；'west update'；检查 'west --version' 与 'cmake'/ninja 路径；清理 build/pristine 重试 | 系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本 |

## 命令 / 代码片段

```c
/* nRF5340 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：Guru Meditation / Zephyr fatal err…；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF5340 的「Guru Meditation / Zephyr fatal err…」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF5340 SoC (QKAA) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：Zephyr 日志级别/后端需配置（RTT/UART）；设备树节点 disabled 会导致 API 返回 -ENODEV。
- 边界条件：检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「Guru Meditation / Zephyr fatal err…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Guru Meditation / Zephyr fatal err…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- nRF5340 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-nrf53-error-002](./r01-nrf53-error-002.md)

---

**上一篇**：[nRF5340 错误码速查表：RTC/TIMER 中断不触发/周期不对（nRF5340 Audi](./r01-nrf53-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 错误码速查表：SAADC 读数为 0/异常（nRF5340-DK (PCA100](./r01-nrf53-error-004.md)
