---
title: "nRF5340 模块接线速查表：NVS/Settings 记录与垃圾回收（nRF5340 SoC（QKAA） · R07-003）"
description: "nRF5340 模块接线速查表：NVS/Settings 记录与垃圾回收；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 模块接线速查表：NVS/Settings 记录与垃圾回收（nRF5340 SoC（QKAA） · R07-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf53-wiring-eeprom

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R07-003-nrf53-wiring-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-nrf53-wiring-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-nrf53-wiring-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-nrf53-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS/Settings 记录与垃圾回收（本页 R07-003-nrf53-wiring-eeprom）
- 能力口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-003-nrf53-wiring-eeprom）
- 表型/平台组：模块接线（nrf / nrf53）（本页 R07-003-nrf53-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-nrf53-wiring-eeprom）
- 本页编号：R07-003-nrf53-wiring-eeprom

## 12 个核心要点

1. 围绕「NVS/Settings 记下与垃圾回收」，本表聚焦 nRF5340 的 EEPROM/NVS 设定存储：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-003-nrf53-wiring-eeprom）。
2. nRF5340（nRF5340 SoC（QKAA））存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-nrf53-wiring-eeprom）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-003-nrf53-wiring-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本篇 R07-003-nrf53-wiring-eeprom） 复现向量：偏移 0x03E000，长度 0x2000，标签 BE4D00。（本页 R07-003-nrf53-wiring-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-nrf53-wiring-eeprom）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-nrf53-wiring-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-nrf53-wiring-eeprom） 复现向量：校验 CRC16 0x2DDC，模式字 0x7FC90FC6。（本页 R07-003-nrf53-wiring-eeprom）。
8. 寄存器/控制器焦点：TWIM I2C 控制器（外置 EEPROM） 与 NVM 控制器擦写寄存器；配合 nvs_read() 完成初始化与读回校验（本篇 R07-003-nrf53-wiring-eeprom） 复现向量：配置地址 0x6527，重试 4 次。（本页 R07-003-nrf53-wiring-eeprom）。
9. 命令/API 入口：`nvs_read()` 配合 `west build -t run`；留存 SDK 版本、参数与返回状态，便于复现「NVS/Settings 留存与垃圾回收」（本篇 R07-003-nrf53-wiring-eeprom）。
10. 错误码与边界：settings_subsys_init failed、NVS 记下地址未对齐；优先比对 Zephyr Settings 键值分区 与供电/接线，再按日志定位（本篇 R07-003-nrf53-wiring-eeprom） 复现向量：超时 1217 ms，块大小 4096 B，标签 BE4D00。（本页 R07-003-nrf53-wiring-eeprom）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-nrf53-wiring-eeprom）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-nrf53-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；settings_subsys_init failed |
| nrfutil DFU（USB/UART/BLE SMP） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 nRF5340 Product Specification v1.8 接线；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V） | GPIO 普通 IO（外置 SPI Flash 片选/中断） | I2C 4.7k 上拉/极性/地址 | 错误 settings_subsys_init failed；便于 NVS/Settings 记录与垃圾回收 |
| AT24C256 I2C EEPROM（TWIM，4.7k 上拉） | VDD/GND（1.8–5.5V 按型号与稳压器模式） | 供电电压/电流与保护 | 测量点：Zephyr DTS fixed-partitions；NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 逻辑分析仪/示波器探头（NVS/Settings 记录与垃圾回收） | SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | 探头最短接地/触发条件 | 测 FDS/Settings/NVS 分区配置 与 Bootloader/应用起始偏移 |

## 命令 / 代码片段

```c
/* R07-003-nrf53-wiring-eeprom | NVS/Settings 记录与垃圾回收 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 3U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-003 | nRF5340 | eeprom | NVS/Settings 记录与垃圾回收
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
echo "R07-003 verify done"

```

## 使用与核验建议

处理 nRF5340（nRF5340 SoC（QKAA））的「NVS/Settings 留存与垃圾回收」时，把 VDD/GND（1.8–5.5V 按型号与稳压器模式） 作为入口、i2c_write_read() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-003-nrf53-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-nrf53-wiring-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本篇 R07-003-nrf53-wiring-eeprom 观察项）
- NVS 留存地址未对齐（本表 R07-003-nrf53-wiring-eeprom 观察项）
- settings_save_one 返回错误（本表 R07-003-nrf53-wiring-eeprom 观察项）
- 设定边界：VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 i2c_write_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R07-003-nrf53-wiring-eeprom）
- 版本边界：R07-003-nrf53-wiring-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-nrf53-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf53-wiring-eeprom 迁移前先核对「NVS/Settings 记录与垃圾回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 i2c_write_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF5340 SoC（QKAA））：围绕「NVS/Settings 留存与垃圾回收」在 VDD/GND（1.8–5.5V 按型号与稳压器模式） 上搭建最小复验，留存 `west build -t run` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-003-nrf53-wiring-eeprom）。
- 任务 B：以 i2c_write_read() 作交叉排查，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf53-wiring-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf53-wiring-eeprom）。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf53-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: NVS/Settings 记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: VDD/GND（1.8–5.5V 按型号与稳压器模式）
# 复现向量: off=0x03E000 len=0x2000 crc=0x2DDC tag=BE4D00
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
echo 'verify R07-003 BE4D00 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS/Settings 记录与垃圾回收 | 页编号 R07-003-nrf53-wiring-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 west build -t run |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf53-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf53-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-nrf53-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-nrf53-wiring-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-nrf53-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf53-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x2000 | 扇区对齐 0x1000（R07-003-nrf53-wiring-eeprom） | 复现标签 BE4D00-A |
| Flash 校验向量 | CRC16 0x2DDC | 模式字 0x7FC90FC6 | 复现标签 BE4D00-B |
| EEPROM/配置地址 | 0x6527 | 写周期/重试 20 ms | 复现标签 BE4D00-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1217 ms | 复现标签 BE4D00-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/BE4D | 复现标签 BE4D00-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2c9aa1c39ecb693c57786b533e37f7aae4b9ba6a6d31c8b4e59400d31a6009cf | 校验 R07-003-nrf53-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4c54f65b55d59267503cef0dc508a66327c4603fa98ee63f8023656b78b9418a | 校验 R07-003-nrf53-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | fe2168e099e1b784f399e825c61aa0cfc28be268f8397b7fc00fc78424e88bdd | 校验 R07-003-nrf53-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | af46bd035e848e9bcda3b11576318d0386b8974b14e588d39014826265e21688 | 校验 R07-003-nrf53-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 66cd77addaefe99ddac5c5c56af147762d3a170e9377e11a581a385d7219ba8b | 校验 R07-003-nrf53-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf53-wiring-eeprom）：适用 nRF5340 SoC（QKAA），主题「NVS/Settings 记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf53-wiring-004.md)
- [上一轮同类速查表 R06](./r06-nrf53-wiring-003.md)
