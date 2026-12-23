---
title: "nRF52/53/54 跨系列错误码速查表：nrfjprog ERROR: Could not connect …（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）"
description: "nRF52/53/54 跨系列错误码速查表：nrfjprog ERROR: Could not connect …；适用 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52-DK vs nRF5340-DK vs nRF54L15-DK / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# nRF52/53/54 跨系列错误码速查表：nrfjprog ERROR: Could not connect …（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：错误码（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **nrfjprog ERROR: Could not connect to the debug probe / No debuggers found**：可能原因：调试器驱动/权限/USB 线/板载调试器固件/目标未供电；排查与修复：检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；`nrfutil device list` 或 `nrfjprog --ids` 查设备；边界/易误判：DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线。
2. **CONFIG_xxx not defined / Kconfig warning** — 触发条件：配置项名称拼写/依赖未满足/驱动未启用/prj.conf 覆盖；处理步骤：用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变；注意：不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准；先保留原始日志/错误码再修改。
3. **UARTE 收不到数据/乱码**：原因引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置；修复确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND；边界条件/易错：nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **编译时报 Python/CMake/west 依赖错误**：可能原因：venv 未激活/工具链版本/子模块未更新/PATH 污染；排查与修复：使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；`west update`；检查 `west --version` 与 `cmake`/ninja 路径；清理 build/pristine 重试；边界/易误判：系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本。
5. **SPIM/SPIS 无时钟/数据错位** — 触发条件：PSEL 引脚/CS 控制/模式/频率/EasyDMA 长度/多从机冲突；处理步骤：检查设备树 pinctrl 与 CS 引脚；确认 SPIM 配置与从设备 CPOL/CPHA；降低频率；用逻辑分析仪抓 SCK/MOSI/CS；检查 RXD/TXD 缓冲与长度；注意：nRF SPIM 硬件管理 CS；多从机需额外 GPIO CS 或 SPIS 模式；DK 上引脚可能复用；先保留原始日志/错误码再修改。
6. **Zephyr 设备树改了不生效 / 外设 probe 失败**：原因 overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突；修复确认 overlay 文件名与 `-DEXTRA_DTC_OVERLAY_FILE`/`CONFIG_DTC_OVERLAY` 配置；查看 `build/zephyr/zephyr.dts` 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误；边界条件/易错：NCS 版本/board 变体影响默认 devicetree；`west build --pristine` 清除缓存；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **TWIM error -5 (EIO) / I2C NACK / 通信失败**：可能原因：从机地址错/接线/上拉缺失/引脚映射错/设备未上电；排查与修复：确认 SDA/SCL 4.7kΩ 上拉到 3.3V；核对设备树 pinctrl 引脚与 DK 实际接线；用逻辑分析仪；扫描 I2C 地址；确认外设供电与共地；边界/易误判：nRF DK 上 TWI 默认引脚可能被其他外设/按键占用；TWIM 引脚可重映射。
8. **nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device** — 触发条件：APPROTECT 启用/调试接口保护/芯片型号/探针不支持；处理步骤：执行 `nrfjprog --recover`（会擦除设备并解除 APPROTECT）；确认 `-f NRF52/NRF53` 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本；注意：量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据；先保留原始日志/错误码再修改。
9. **SAADC 读数为 0/异常**：原因通道引脚未配置/PSEL 错/未启用/输入超范围/参考设置/缓冲区问题；修复检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压；边界条件/易错：nRF52/53/54 SAADC 寄存器/通道配置不同；EasyDMA 缓冲区需常驻 RAM；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **EasyDMA 缓冲区数据错误/越界**：可能原因：缓冲区位于栈/被释放/未对齐/长度超限/缓存；排查与修复：使用 static/全局或在生命周期内保持的 RAM 缓冲区；检查 MAXCNT/地址对齐；等待 END 事件/回调后再复用；避免 DMA 期间修改缓冲；边界/易误判：nRF EasyDMA 要求 RAM 地址/长度约束；Zephyr 驱动管理缓冲区时不要绕过 API 直接改。
11. **devicetree error / undefined node / pin conflict** — 触发条件：设备树 overlay 语法/节点引用错误/pinctrl 引脚冲突/board dts 不匹配；处理步骤：检查 overlay 的 `&i2c0` 等 phandle 与 `status = "okay"`；运行 `west build -t menuconfig` 或查看 `build/zephyr/zephyr.dts`/warning；核对 pinctrl 引脚不重复；注意：同一引脚被两个外设使用会在构建或运行时冲突；nRF53 应用核/网络核设备树分开；先保留原始日志/错误码再修改。
12. **Guru Meditation / Zephyr fatal error / Kernel panic**：原因空指针/栈溢出/未初始化设备/断言/内存越界/ISR 错误；修复查看串口/RTT 日志与 backtrace；增大栈 `CONFIG_MAIN_STACK_SIZE`；检查设备树外设状态与驱动返回值；启用 ASan/logger；用 GDB 定位；边界条件/易错：Zephyr 日志级别/后端需配置（RTT/UART）；设备树节点 disabled 会导致 API 返回 -ENODEV；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| nrfjprog ERROR: Could not connect to the debug probe / No debuggers found | 调试器驱动/权限/USB 线/板载调试器固件/目标未供电 | 检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；'nrfutil device list' 或 'nrfjprog --ids' 查设备 | DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线 |
| CONFIG_xxx not defined / Kconfig warning | 配置项名称拼写/依赖未满足/驱动未启用/prj.conf 覆盖 | 用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变 | 不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准 |
| UARTE 收不到数据/乱码 | 引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置 | 确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND | nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建 |
| 编译时报 Python/CMake/west 依赖错误 | venv 未激活/工具链版本/子模块未更新/PATH 污染 | 使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；'west update'；检查 'west --version' 与 'cmake'/ninja 路径；清理 build/pristine 重试 | 系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本 |
| SPIM/SPIS 无时钟/数据错位 | PSEL 引脚/CS 控制/模式/频率/EasyDMA 长度/多从机冲突 | 检查设备树 pinctrl 与 CS 引脚；确认 SPIM 配置与从设备 CPOL/CPHA；降低频率；用逻辑分析仪抓 SCK/MOSI/CS；检查 RXD/TXD 缓冲与长度 | nRF SPIM 硬件管理 CS；多从机需额外 GPIO CS 或 SPIS 模式；DK 上引脚可能复用 |
| Zephyr 设备树改了不生效 / 外设 probe 失败 | overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突 | 确认 overlay 文件名与 '-DEXTRA_DTC_OVERLAY_FILE'/'CONFIG_DTC_OVERLAY' 配置；查看 'build/zephyr/zephyr.dts' 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误 | NCS 版本/board 变体影响默认 devicetree；'west build --pristine' 清除缓存 |

## 命令 / 代码片段

```c
/* nRF52/53/54 跨系列 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：nrfjprog ERROR: Could not connect …；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF52/53/54 跨系列的「nrfjprog ERROR: Could not connect …」检查单：硬件上先查 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线。
- 边界条件：用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「nrfjprog ERROR: Could not connect …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「nrfjprog ERROR: Could not connect …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-nrf-cross-error-003](./r01-nrf-cross-error-003.md)

---

**上一篇**：[nRF52/53/54 跨系列错误码速查表：west flash: Timeout / Fai](./r01-nrf-cross-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列错误码速查表：RTC/TIMER 中断不触发/周期不对（nRF5](./r01-nrf-cross-error-003.md)
