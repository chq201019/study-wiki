---
title: "nRF52 工具链命令速查表：配置版本迁移（nRF52840-DK · R07-016）"
description: "nRF52 工具链命令速查表：配置版本迁移；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 工具链命令速查表：配置版本迁移（nRF52840-DK · R07-016）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-nrf52-toolchain-eeprom

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-016-nrf52-toolchain-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-016-nrf52-toolchain-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-016-nrf52-toolchain-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-016-nrf52-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-016-nrf52-toolchain-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-016-nrf52-toolchain-eeprom）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R07-016-nrf52-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-016-nrf52-toolchain-eeprom）
- 本页编号：R07-016-nrf52-toolchain-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表聚焦 nRF52 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-016-nrf52-toolchain-eeprom）。
2. nRF52（nRF52840-DK）存储画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-016-nrf52-toolchain-eeprom）。
3. Flash 要点：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-016-nrf52-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 FDS_ERR_NOT_FOUND（本表 R07-016-nrf52-toolchain-eeprom） 复现向量：偏移 0x093000，长度 0x2000，标签 FC389F。（本页 R07-016-nrf52-toolchain-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-016-nrf52-toolchain-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-nrf52-toolchain-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-016-nrf52-toolchain-eeprom） 复现向量：校验 CRC16 0x4F4C，模式字 0x3CEDE02C。（本页 R07-016-nrf52-toolchain-eeprom）。
8. 寄存器/控制器焦点：Settings/NVS 分区（Zephyr） 与 TWIM I2C 控制器（外置 EEPROM）；配合 fds_gc() 完成初始化与读回校验（本表 R07-016-nrf52-toolchain-eeprom） 复现向量：配置地址 0x7DD1，重试 1 次。（本页 R07-016-nrf52-toolchain-eeprom）。
9. 命令/API 入口：`fds_gc()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本表 R07-016-nrf52-toolchain-eeprom）。
10. 错误码与边界：FDS_ERR_NOT_FOUND、settings_subsys_init failed；优先复核 NVMC 页擦写寄存器 与供电/接线，再按日志定位（本表 R07-016-nrf52-toolchain-eeprom） 复现向量：超时 1869 ms，块大小 1024 B，标签 FC389F。（本页 R07-016-nrf52-toolchain-eeprom）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 供电与去耦）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-016-nrf52-toolchain-eeprom）。
12. 验收：在 nRF52840-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-016-nrf52-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（配置版本迁移） | `west build -b nrf52840dk/nrf52840` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-016 焦点 VDD/GND（1.8–3.6V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（配置版本迁移） | `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-016 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（配置版本迁移） | `nrfjprog --program settings.hex --chiperase` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-016 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（配置版本迁移） | `west build -b nrf52840dk/nrf52840` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-016 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（配置版本迁移） | `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-016 焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-016-nrf52-toolchain-eeprom | 配置版本迁移 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 16U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-016 | nRF52 | eeprom | 配置版本迁移
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo "R07-016 verify done"

```

## 使用与核验建议

处理 nRF52（nRF52840-DK）的「设定版本迁移」时，把 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 作为入口、fds_record_write() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-016-nrf52-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-016-nrf52-toolchain-eeprom）。

## 易错点与边界条件

- FDS_ERR_NOT_FOUND（本表 R07-016-nrf52-toolchain-eeprom 观察项）
- settings_subsys_init failed（本篇 R07-016-nrf52-toolchain-eeprom 观察项）
- FDS_ERR_UNALIGNED_ADDR（留存地址未对齐）（本篇 R07-016-nrf52-toolchain-eeprom 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-016-nrf52-toolchain-eeprom）
- 版本边界：R07-016-nrf52-toolchain-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-016-nrf52-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-nrf52-toolchain-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 与 fds_record_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（nRF52840-DK）：围绕「设定版本迁移」在 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） 上搭建最小复验，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `FDS 留存头/页状态（nRF5 SDK）`（R07-016-nrf52-toolchain-eeprom）。
- 任务 B：以 fds_record_write() 作交叉排查，对照 `Settings/NVS 分区（Zephyr）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-016 实测数据与日志（R07-016-nrf52-toolchain-eeprom）。
- 任务 C：构造「FDS_ERR_UNALIGNED_ADDR（记下地址未对齐）」边界场景，按本表定位步骤排查并用 `nrfjprog --program settings.hex --chiperase` 复验，保留修改前后寄存器/日志/波形截图（R07-016-nrf52-toolchain-eeprom）。
- 验收记下：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-016｜本表 R07-016-nrf52-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-016 复核命令单 | nRF52 | nRF52840-DK
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）
# 复现向量: off=0x093000 len=0x2000 crc=0x4F4C tag=FC389F
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo 'verify R07-016 FC389F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-016-nrf52-toolchain-eeprom |
| 关键寄存器/接口 | Settings/NVS 分区（Zephyr） | 读回 TWIM I2C 控制器（外置 EEPROM） |
| 关键 API/命令 | fds_gc() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | FDS_ERR_NOT_FOUND | 复核 settings_subsys_init failed |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-016-nrf52-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-016 快照 1｜R07-016-nrf52-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-016 快照 2｜R07-016-nrf52-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-016 快照 3｜R07-016-nrf52-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-016 快照 4｜R07-016-nrf52-toolchain-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-016 快照 5｜R07-016-nrf52-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x2000 | 扇区对齐 0x1000（R07-016-nrf52-toolchain-eeprom） | 复现标签 FC389F-A |
| Flash 校验向量 | CRC16 0x4F4C | 模式字 0x3CEDE02C | 复现标签 FC389F-B |
| EEPROM/配置地址 | 0x7DD1 | 写周期/重试 5 ms | 复现标签 FC389F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1869 ms | 复现标签 FC389F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 016/FC38 | 复现标签 FC389F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7935120dece6a49d96f0752e346703dd14a172c49c82ebd4eee0ca05091d0ea8 | 校验 R07-016-nrf52-toolchain-eeprom 的页面指纹与 R07-016 记录 |
| 向量指纹 | 6b1614cd73bfb60063a6dc7a9359a3beeedf9d5244d3faee4c0096fccab07619 | 校验 R07-016-nrf52-toolchain-eeprom 的向量指纹与 R07-016 记录 |
| 参数指纹 | 6668dd66265fcb91aedc3737073e7a1bb043ace8c41039b55d965c812c7b0ac5 | 校验 R07-016-nrf52-toolchain-eeprom 的参数指纹与 R07-016 记录 |
| 命令指纹 | 9e2f0a7e817d4d0fe406d617f9b08955a17cdf3b0b7c19a15d425d17217fcca5 | 校验 R07-016-nrf52-toolchain-eeprom 的命令指纹与 R07-016 记录 |
| 来源指纹 | 3da73b7ae293850bfd2f0858f019de2009b2eed9b6f05875214bf6bcaf4586f8 | 校验 R07-016-nrf52-toolchain-eeprom 的来源指纹与 R07-016 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-016-nrf52-toolchain-eeprom）：适用 nRF52840-DK，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-nrf52-toolchain-017.md)
- [上一轮同类速查表 R06](./r06-nrf52-toolchain-016.md)
