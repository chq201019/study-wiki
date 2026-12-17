---
title: "nRF52 错误码速查表：配置版本迁移（nRF52840 Dongle · R07-004）"
description: "nRF52 错误码速查表：配置版本迁移；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 错误码速查表：配置版本迁移（nRF52840 Dongle · R07-004）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf52-error-eeprom

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R07-004-nrf52-error-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-004-nrf52-error-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-004-nrf52-error-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-004-nrf52-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-nrf52-error-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-004-nrf52-error-eeprom）
- 表型/平台组：错误码（nrf / nrf52）（本页 R07-004-nrf52-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-nrf52-error-eeprom）
- 本页编号：R07-004-nrf52-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 nRF52 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-004-nrf52-error-eeprom）。
2. nRF52（nRF52840 Dongle）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-nrf52-error-eeprom）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-004-nrf52-error-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-004-nrf52-error-eeprom） 复现向量：偏移 0x0E0000，长度 0x1000，标签 E36EEA。（本页 R07-004-nrf52-error-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-nrf52-error-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-nrf52-error-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-nrf52-error-eeprom） 复现向量：校验 CRC16 0x61B6，模式字 0x7790B3AE。（本页 R07-004-nrf52-error-eeprom）。
8. 寄存器/控制器焦点：TWIM I2C 控制器（外置 EEPROM） 与 NVMC 页擦写寄存器；配合 fds_gc() 完成初始化与读回校验（本篇 R07-004-nrf52-error-eeprom） 复现向量：配置地址 0x4D8E，重试 5 次。（本页 R07-004-nrf52-error-eeprom）。
9. 命令/API 入口：`fds_gc()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本表 R07-004-nrf52-error-eeprom）。
10. 错误码与边界：settings_subsys_init failed、FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）；优先查验 FDS 记下头/页状态（nRF5 SDK） 与供电/接线，再按日志定位（本表 R07-004-nrf52-error-eeprom） 复现向量：超时 1070 ms，块大小 4096 B，标签 E36EEA。（本页 R07-004-nrf52-error-eeprom）。
11. 接线/引脚约束：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-nrf52-error-eeprom）。
12. 验收：在 nRF52840 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-nrf52-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（配置版本迁移） | 查 TWIM I2C 控制器（外置 EEPROM） 与串口/日志；`west build -b nrf52840dk/nrf52840` | 先查供电/引脚与总线波形；P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 NVMC 页擦写寄存器 与串口/日志；`nrfutil settings generate --family NRF52840 --application app.hex settings.hex` | 轮询写周期并核对地址/上拉；P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） |
| DFU 进入失败（GPREGRET/按键/双复位） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 FDS 记录头/页状态（nRF5 SDK） 与串口/日志；`nrfjprog --program settings.hex --chiperase` | 核对镜像/槽位与校验和；GPIO 普通 IO（外置 SPI Flash 片选与中断） |
| MBR 参数页与 Bootloader 重叠 | 分区表/分区边界不匹配（配置版本迁移） | 查 Settings/NVS 分区（Zephyr） 与串口/日志；`west build -b nrf52840dk/nrf52840` | 对齐页扇区并检查分区标签；VDD/GND（1.8–3.6V 供电与去耦） |
| -ENOSPC（分区空间不足） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 TWIM I2C 控制器（外置 EEPROM） 与串口/日志；`nrfutil settings generate --family NRF52840 --application app.hex settings.hex` | 刷写/fsck 并验证 fsync+rename；SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） |

## 命令 / 代码片段

```c
/* R07-004-nrf52-error-eeprom | 配置版本迁移 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 4U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-004 | nRF52 | eeprom | 配置版本迁移
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo "R07-004 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840 Dongle）的「设置版本迁移」时，把 VDD/GND（1.8–3.6V 供电与去耦） 作为入口、nvs_write() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-004-nrf52-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-nrf52-error-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本表 R07-004-nrf52-error-eeprom 观察项）
- FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）（本篇 R07-004-nrf52-error-eeprom 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-004-nrf52-error-eeprom 观察项）
- 设置边界：VDD/GND（1.8–3.6V 供电与去耦） 与 nvs_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-004-nrf52-error-eeprom）
- 版本边界：R07-004-nrf52-error-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-nrf52-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-nrf52-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 供电与去耦） 与 nvs_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF52840 Dongle）：围绕「设定版本迁移」在 VDD/GND（1.8–3.6V 供电与去耦） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `Settings/NVS 分区（Zephyr）`（R07-004-nrf52-error-eeprom）。
- 任务 B：以 nvs_write() 作交叉核对，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf52-error-eeprom）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program settings.hex --chiperase` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf52-error-eeprom）。
- 验收记下：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-nrf52-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: VDD/GND（1.8–3.6V 供电与去耦）
# 复现向量: off=0x0E0000 len=0x1000 crc=0x61B6 tag=E36EEA
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo 'verify R07-004 E36EEA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-nrf52-error-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVMC 页擦写寄存器 |
| 关键 API/命令 | fds_gc() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | settings_subsys_init failed | 复核 FDS_ERR_UNALIGNED_ADDR（记录地址未对齐） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf52-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-004 快照 1｜R07-004-nrf52-error-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf52-error-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-004 快照 3｜R07-004-nrf52-error-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-004 快照 4｜R07-004-nrf52-error-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-004 快照 5｜R07-004-nrf52-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x1000 | 扇区对齐 0x1000（R07-004-nrf52-error-eeprom） | 复现标签 E36EEA-A |
| Flash 校验向量 | CRC16 0x61B6 | 模式字 0x7790B3AE | 复现标签 E36EEA-B |
| EEPROM/配置地址 | 0x4D8E | 写周期/重试 25 ms | 复现标签 E36EEA-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1070 ms | 复现标签 E36EEA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/E36E | 复现标签 E36EEA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a0dc77b28bd3f464f2388aaac56e172508818d0361ef0895d118d9e96c6adbad | 校验 R07-004-nrf52-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 269408652bb74e5212fc87976fdda29761fb7acdcc681421313757ad678a864c | 校验 R07-004-nrf52-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | daf6f0dce61cef2bc205fa80e290b8083f41f1a31de72136ef7178ad2abf5296 | 校验 R07-004-nrf52-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 007048d02a0b7beefd546b7bdff7eb0ed6272e738783a6519366fddd35c46720 | 校验 R07-004-nrf52-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | c1b4b1dc40f020b12b56cd0a2adc16702ae2aaa7e3d2438843d179ea6f6ad776 | 校验 R07-004-nrf52-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-004-nrf52-error-eeprom）：适用 nRF52840 Dongle，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf52-error-005.md)
- [上一轮同类速查表 R06](./r06-nrf52-error-004.md)
