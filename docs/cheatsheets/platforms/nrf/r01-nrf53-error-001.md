---
title: "nRF5340 错误码速查表：UARTE 收不到数据/乱码（nRF5340-DK (PCA10095)）"
description: "nRF5340 错误码速查表：UARTE 收不到数据/乱码；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK (PCA10095) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# nRF5340 错误码速查表：UARTE 收不到数据/乱码（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：错误码（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UARTE 收不到数据/乱码**：可能原因：引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置；排查与修复：确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND；边界/易误判：nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建。
2. **CONFIG_xxx not defined / Kconfig warning** — 触发条件：配置项名称拼写/依赖未满足/驱动未启用/prj.conf 覆盖；处理步骤：用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变；注意：不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准；先保留原始日志/错误码再修改。
3. **nfc: init failed / NFCT 无响应**：原因 NFC 引脚/天线匹配/未使能 NFCT/线圈断开；修复确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试；边界条件/易错：使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Zephyr 设备树改了不生效 / 外设 probe 失败**：可能原因：overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突；排查与修复：确认 overlay 文件名与 `-DEXTRA_DTC_OVERLAY_FILE`/`CONFIG_DTC_OVERLAY` 配置；查看 `build/zephyr/zephyr.dts` 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误；边界/易误判：NCS 版本/board 变体影响默认 devicetree；`west build --pristine` 清除缓存。
5. **devicetree error / undefined node / pin conflict** — 触发条件：设备树 overlay 语法/节点引用错误/pinctrl 引脚冲突/board dts 不匹配；处理步骤：检查 overlay 的 `&i2c0` 等 phandle 与 `status = "okay"`；运行 `west build -t menuconfig` 或查看 `build/zephyr/zephyr.dts`/warning；核对 pinctrl 引脚不重复；注意：同一引脚被两个外设使用会在构建或运行时冲突；nRF53 应用核/网络核设备树分开；先保留原始日志/错误码再修改。
6. **nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device**：原因 APPROTECT 启用/调试接口保护/芯片型号/探针不支持；修复执行 `nrfjprog --recover`（会擦除设备并解除 APPROTECT）；确认 `-f NRF52/NRF53` 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本；边界条件/易错：量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **west flash: Timeout / Failed to flash / verify failed**：可能原因：调试器连接/目标锁定/固件过大/多核地址/DFU/供电；排查与修复：检查 `nrfjprog --recover`；确认 merged.hex 与地址；nRF5340 双核均需烧录/合并；降低 SWD 速度；检查供电与线材；边界/易误判：nRF5340 应用核/网络核分开烧录时需分别指定 `--domain`/构建 target；merged.hex 包含两核。
8. **SAADC 读数为 0/异常** — 触发条件：通道引脚未配置/PSEL 错/未启用/输入超范围/参考设置/缓冲区问题；处理步骤：检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压；注意：nRF52/53/54 SAADC 寄存器/通道配置不同；EasyDMA 缓冲区需常驻 RAM；先保留原始日志/错误码再修改。
9. **编译时报 Python/CMake/west 依赖错误**：原因 venv 未激活/工具链版本/子模块未更新/PATH 污染；修复使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；`west update`；检查 `west --version` 与 `cmake`/ninja 路径；清理 build/pristine 重试；边界条件/易错：系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **RTC/TIMER 中断不触发/周期不对**：可能原因：时钟源未启动/预分频/CC 值/PPI 连接/中断使能/LFCLK 源精度；排查与修复：确认 LFCLK 启动并稳定；计算 RTC 预分频（32768Hz）；检查 CC 与 INTENSET；PPI 配置 EEP/EEP；清事件/中断标志；边界/易误判：RTC 需要 LFCLK；TIMER 使用 PCLK 睡眠停止；低功耗定时用 RTC。
11. **EasyDMA 缓冲区数据错误/越界** — 触发条件：缓冲区位于栈/被释放/未对齐/长度超限/缓存；处理步骤：使用 static/全局或在生命周期内保持的 RAM 缓冲区；检查 MAXCNT/地址对齐；等待 END 事件/回调后再复用；避免 DMA 期间修改缓冲；注意：nRF EasyDMA 要求 RAM 地址/长度约束；Zephyr 驱动管理缓冲区时不要绕过 API 直接改；先保留原始日志/错误码再修改。
12. **HardFault / M33 fault on nRF53/nRF54**：原因 TrustZone/安全属性/非法访问/栈溢出/未初始化时钟/APPROTECT；修复查 fault 状态寄存器与 backtrace；确认安全/非安全分区与外设权限；检查栈大小；用 GDB/J-Link；确认固件/板卡 target 正确；边界条件/易错：TrustZone 配置错误会导致外设访问 fault；nRF53 跨核共享内存/IPC 配置需正确；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| UARTE 收不到数据/乱码 | 引脚 PSEL 配置/波特率/流控/DK 虚拟串口占用/RTT/console 配置 | 确认设备树 uart 引脚与 DK 接线（P0.06 TX/P0.08 RX）；波特率匹配；检查 console 是否占用了同一 UART；使用外部 USB-TTL 交叉 TX/RX/GND | nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建 |
| CONFIG_xxx not defined / Kconfig warning | 配置项名称拼写/依赖未满足/驱动未启用/prj.conf 覆盖 | 用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变 | 不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准 |
| nfc: init failed / NFCT 无响应 | NFC 引脚/天线匹配/未使能 NFCT/线圈断开 | 确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试 | 使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS |
| Zephyr 设备树改了不生效 / 外设 probe 失败 | overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突 | 确认 overlay 文件名与 '-DEXTRA_DTC_OVERLAY_FILE'/'CONFIG_DTC_OVERLAY' 配置；查看 'build/zephyr/zephyr.dts' 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误 | NCS 版本/board 变体影响默认 devicetree；'west build --pristine' 清除缓存 |
| devicetree error / undefined node / pin conflict | 设备树 overlay 语法/节点引用错误/pinctrl 引脚冲突/board dts 不匹配 | 检查 overlay 的 '&i2c0' 等 phandle 与 'status = "okay"'；运行 'west build -t menuconfig' 或查看 'build/zephyr/zephyr.dts'/warning；核对 pinctrl 引脚不重复 | 同一引脚被两个外设使用会在构建或运行时冲突；nRF53 应用核/网络核设备树分开 |
| nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device | APPROTECT 启用/调试接口保护/芯片型号/探针不支持 | 执行 'nrfjprog --recover'（会擦除设备并解除 APPROTECT）；确认 '-f NRF52/NRF53' 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本 | 量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据 |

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
    // 备注：UARTE 收不到数据/乱码；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF5340 的「UARTE 收不到数据/乱码」检查单：硬件上先查 nRF5340-DK (PCA10095) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：nRF Connect SDK console 默认可能用 UART0/RTT；修改 overlay 后需重建。
- 边界条件：用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「UARTE 收不到数据/乱码」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UARTE 收不到数据/乱码」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-nrf53-error-004](./r01-nrf53-error-004.md)

---

**上一篇**：[nRF5340 API 对照速查表：PPI/事件联动（nRF5340 SoC (QKAA)](./r01-nrf53-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 错误码速查表：RTC/TIMER 中断不触发/周期不对（nRF5340 Audi](./r01-nrf53-error-002.md)
