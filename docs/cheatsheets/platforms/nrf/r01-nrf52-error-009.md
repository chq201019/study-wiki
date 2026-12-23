---
title: "nRF52 错误码速查表：CONFIG_xxx not defined / Kconfig w…（nRF52840-DK (PCA10056)）"
description: "nRF52 错误码速查表：CONFIG_xxx not defined / Kconfig w…；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 错误码速查表：CONFIG_xxx not defined / Kconfig w…（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：错误码（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CONFIG_xxx not defined / Kconfig warning**：可能原因：配置项名称拼写/依赖未满足/驱动未启用/prj.conf 覆盖；排查与修复：用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变；边界/易误判：不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准。
2. **nfc: init failed / NFCT 无响应** — 触发条件：NFC 引脚/天线匹配/未使能 NFCT/线圈断开；处理步骤：确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试；注意：使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS；先保留原始日志/错误码再修改。
3. **nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device**：原因 APPROTECT 启用/调试接口保护/芯片型号/探针不支持；修复执行 `nrfjprog --recover`（会擦除设备并解除 APPROTECT）；确认 `-f NRF52/NRF53` 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本；边界条件/易错：量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **功耗过高（睡眠电流 mA 级而非 µA）**：可能原因：调试器连接/未进入 System OFF/LFCLK 未配置/外设未关/引脚悬空/DC-DC 配置；排查与修复：断开调试器/使用 PPK2 供电测量；确认代码进入睡眠；关闭未用外设/时钟与引脚；配置 LFCLK；检查 DK 上 LED/跳帽/外设漏电；边界/易误判：DK 板载调试器/LED/串口芯片本身耗电，测芯片功耗需隔离/用 PPK2；System ON idle 与 System OFF 差异大。
5. **Zephyr 设备树改了不生效 / 外设 probe 失败** — 触发条件：overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突；处理步骤：确认 overlay 文件名与 `-DEXTRA_DTC_OVERLAY_FILE`/`CONFIG_DTC_OVERLAY` 配置；查看 `build/zephyr/zephyr.dts` 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误；注意：NCS 版本/board 变体影响默认 devicetree；`west build --pristine` 清除缓存；先保留原始日志/错误码再修改。
6. **SAADC 读数为 0/异常**：原因通道引脚未配置/PSEL 错/未启用/输入超范围/参考设置/缓冲区问题；修复检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压；边界条件/易错：nRF52/53/54 SAADC 寄存器/通道配置不同；EasyDMA 缓冲区需常驻 RAM；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **BLE 广播/连接失败 / HCI error**：可能原因：协议栈配置/时钟 LFCLK/天线/广播参数/连接间隔/内存；排查与修复：确认 `CONFIG_BT` 与协议栈配置；LFCLK 32.768kHz 正常；广播数据长度/名称；用 nRF Connect 手机 App 扫描；查看 HCI 日志/RTT；边界/易误判：nRF5340 BLE 控制器运行在网络核，需正确构建/烧录 cpunet 固件；nRF54 需匹配 NCS 版本。
8. **编译时报 Python/CMake/west 依赖错误** — 触发条件：venv 未激活/工具链版本/子模块未更新/PATH 污染；处理步骤：使用 NCS 官方工具链管理器（nrfutil toolchain-manager）或干净 venv；`west update`；检查 `west --version` 与 `cmake`/ninja 路径；清理 build/pristine 重试；注意：系统 Python 与 NCS venv 混用是常见错误；按官方 Getting Started 安装版本；先保留原始日志/错误码再修改。
9. **DFU/OTA 更新失败**：原因签名密钥/MCUboot 分区/固件格式/APPROTECT/DFU 传输；修复确认 MCUboot 分区表与签名密钥；使用 `west sign`/`nrfutil dfu` 正确生成包；串口/BLE DFU 传输；检查日志与版本/回滚；边界条件/易错：APPROTECT/安全启动会影响 DFU；nRF53 双核固件需一起更新（如适用）；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **devicetree error / undefined node / pin conflict**：可能原因：设备树 overlay 语法/节点引用错误/pinctrl 引脚冲突/board dts 不匹配；排查与修复：检查 overlay 的 `&i2c0` 等 phandle 与 `status = "okay"`；运行 `west build -t menuconfig` 或查看 `build/zephyr/zephyr.dts`/warning；核对 pinctrl 引脚不重复；边界/易误判：同一引脚被两个外设使用会在构建或运行时冲突；nRF53 应用核/网络核设备树分开。
11. **nrfjprog ERROR: Could not connect to the debug probe / No debuggers found** — 触发条件：调试器驱动/权限/USB 线/板载调试器固件/目标未供电；处理步骤：检查 USB 连接与供电；安装 nRF Command Line Tools/J-Link 驱动；Linux udev 权限；换 USB 口/线；`nrfutil device list` 或 `nrfjprog --ids` 查设备；注意：DK 板载调试器与目标之间跳帽/供电选择需正确；外接 J-Link 时 SWD 接线；先保留原始日志/错误码再修改。
12. **HardFault / M33 fault on nRF53/nRF54**：原因 TrustZone/安全属性/非法访问/栈溢出/未初始化时钟/APPROTECT；修复查 fault 状态寄存器与 backtrace；确认安全/非安全分区与外设权限；检查栈大小；用 GDB/J-Link；确认固件/板卡 target 正确；边界条件/易错：TrustZone 配置错误会导致外设访问 fault；nRF53 跨核共享内存/IPC 配置需正确；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| CONFIG_xxx not defined / Kconfig warning | 配置项名称拼写/依赖未满足/驱动未启用/prj.conf 覆盖 | 用 menuconfig 搜索配置项与实际依赖；确认对应驱动/子系统已启用；检查构建日志中的 warning；不同 NCS 版本 config 名可能变 | 不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准 |
| nfc: init failed / NFCT 无响应 | NFC 引脚/天线匹配/未使能 NFCT/线圈断开 | 确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试 | 使用 NFCT 时引脚不能作 GPIO；nRF54 等型号 NFC 支持情况需查 PS |
| nrfjprog: ERROR: The connected debug probe does not support this device / Cannot access device | APPROTECT 启用/调试接口保护/芯片型号/探针不支持 | 执行 'nrfjprog --recover'（会擦除设备并解除 APPROTECT）；确认 '-f NRF52/NRF53' 与芯片匹配；nRF54 使用支持新器件的 nrfutil/J-Link 版本 | 量产开启 APPROTECT 后必须走恢复/解锁流程；恢复会丢失 Flash 数据 |
| 功耗过高（睡眠电流 mA 级而非 µA） | 调试器连接/未进入 System OFF/LFCLK 未配置/外设未关/引脚悬空/DC-DC 配置 | 断开调试器/使用 PPK2 供电测量；确认代码进入睡眠；关闭未用外设/时钟与引脚；配置 LFCLK；检查 DK 上 LED/跳帽/外设漏电 | DK 板载调试器/LED/串口芯片本身耗电，测芯片功耗需隔离/用 PPK2；System ON idle 与 System OFF 差异大 |
| Zephyr 设备树改了不生效 / 外设 probe 失败 | overlay 未加载/board target 不对/DTS 语法/驱动未启用/引脚冲突 | 确认 overlay 文件名与 '-DEXTRA_DTC_OVERLAY_FILE'/'CONFIG_DTC_OVERLAY' 配置；查看 'build/zephyr/zephyr.dts' 验证节点；检查 Kconfig 驱动；dmesg/日志看 probe 错误 | NCS 版本/board 变体影响默认 devicetree；'west build --pristine' 清除缓存 |
| SAADC 读数为 0/异常 | 通道引脚未配置/PSEL 错/未启用/输入超范围/参考设置/缓冲区问题 | 检查设备树 adc 节点与通道 psel 配置；使能 SAADC；输入 0–VDD 且增益/参考匹配；确认采样启动与 result 读取/回调；用万用表测引脚电压 | nRF52/53/54 SAADC 寄存器/通道配置不同；EasyDMA 缓冲区需常驻 RAM |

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
    // 备注：CONFIG_xxx not defined / Kconfig w…；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本表用于 nRF52 的「CONFIG_xxx not defined / Kconfig w…」核对：先确认供电/共地与 nRF52840-DK (PCA10056) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：不要凭记忆写 CONFIG_；以当前 NCS 的 Kconfig 与示例 prj.conf 为准。
- 边界条件：确认 P0.09/P0.10（按型号）接 NFC 线圈与调谐电容；设备树 nfct 节点启用；检查天线阻抗；用手机/NFC 读卡器测试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「CONFIG_xxx not defined / Kconfig w…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CONFIG_xxx not defined / Kconfig w…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-nrf52-error-007](./r01-nrf52-error-007.md)

---

**上一篇**：[nRF52 错误码速查表：UARTE 收不到数据/乱码（nRF52832 / nRF52810](./r01-nrf52-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 错误码速查表：TWIM error -5 (EIO) / I2C NACK / 通…](./r01-nrf52-error-010.md)
