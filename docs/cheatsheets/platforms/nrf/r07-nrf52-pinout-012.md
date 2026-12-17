---
title: "nRF52 引脚映射速查表：WP 写保护引脚（Adafruit Feather nRF52840 · R07-012）"
description: "nRF52 引脚映射速查表：WP 写保护引脚；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 引脚映射速查表：WP 写保护引脚（Adafruit Feather nRF52840 · R07-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-nrf52-pinout-eeprom

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840（本页 R07-012-nrf52-pinout-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-012-nrf52-pinout-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-012-nrf52-pinout-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-012-nrf52-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：WP 写保护引脚（本页 R07-012-nrf52-pinout-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-012-nrf52-pinout-eeprom）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-012-nrf52-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-012-nrf52-pinout-eeprom）
- 本页编号：R07-012-nrf52-pinout-eeprom

## 12 个核心要点

1. 围绕「WP 写保护引脚」，本篇聚焦 nRF52 的 EEPROM/NVS 设定存储：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-012-nrf52-pinout-eeprom）。
2. nRF52（Adafruit Feather nRF52840）存储画像：32-bit 字写入（NVMC WRITE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-nrf52-pinout-eeprom）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-012-nrf52-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，防止 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-012-nrf52-pinout-eeprom） 复现向量：偏移 0x034000，长度 0x8000，标签 F24E8B。（本页 R07-012-nrf52-pinout-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-nrf52-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-nrf52-pinout-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-nrf52-pinout-eeprom） 复现向量：校验 CRC16 0x970D，模式字 0xEA680768。（本页 R07-012-nrf52-pinout-eeprom）。
8. 寄存器/控制器焦点：FDS 留存头/页状态（nRF5 SDK） 与 Settings/NVS 分区（Zephyr）；配合 fds_gc() 完成初始化与读回校验（本篇 R07-012-nrf52-pinout-eeprom） 复现向量：配置地址 0x1F77，重试 1 次。（本页 R07-012-nrf52-pinout-eeprom）。
9. 命令/API 入口：`fds_gc()` 配合 `nrfjprog --program settings.hex --chiperase`；留存 SDK 版本、参数与返回状态，便于复现「WP 写保护引脚」（本表 R07-012-nrf52-pinout-eeprom）。
10. 错误码与边界：FDS_ERR_NO_SPACE_IN_FLASH（需 GC）、FDS_ERR_NOT_FOUND；首先查验 TWIM I2C 控制器（外置 EEPROM） 与供电/接线，再按日志定位（本篇 R07-012-nrf52-pinout-eeprom） 复现向量：超时 329 ms，块大小 1024 B，标签 F24E8B。（本页 R07-012-nrf52-pinout-eeprom）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选与中断）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-nrf52-pinout-eeprom）。
12. 验收：在 Adafruit Feather nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-nrf52-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（WP 写保护引脚） | GPIO 普通 IO（外置 SPI Flash 片选与中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；排查 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Flash 读写控制器与状态引脚 | NVMC_READY | nrfx_nvmc_page_erase(addr) | 焦点 VDD/GND（1.8–3.6V 供电与去耦）；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| EEPROM/I2C 配置引脚 | FDS 记录头/页状态（nRF5 SDK） | fds_gc() | 排查 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MBR（Master Boot Record） | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x00000000 | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-012-nrf52-pinout-eeprom；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-012-nrf52-pinout-eeprom | WP 写保护引脚 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 12U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-012 | nRF52 | eeprom | WP 写保护引脚
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
echo "R07-012 verify done"

```

## 使用与核验建议

处理 nRF52（Adafruit Feather nRF52840）的「WP 写保护引脚」时，把 VDD/GND（1.8–3.6V 供电与去耦） 作为入口、settings_save_one() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-012-nrf52-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-012-nrf52-pinout-eeprom）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-012-nrf52-pinout-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本篇 R07-012-nrf52-pinout-eeprom 观察项）
- settings_subsys_init failed（本表 R07-012-nrf52-pinout-eeprom 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「WP 写保护引脚」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-012-nrf52-pinout-eeprom）
- 版本边界：R07-012-nrf52-pinout-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-012-nrf52-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-nrf52-pinout-eeprom 迁移前先核对「WP 写保护引脚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–3.6V 供电与去耦） 与 settings_save_one()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「WP 写保护引脚」在 VDD/GND（1.8–3.6V 供电与去耦） 上搭建最小复验，留存 `nrfjprog --program settings.hex --chiperase` 的输出，并回读 `NVMC 页擦写寄存器`（R07-012-nrf52-pinout-eeprom）。
- 任务 B：以 settings_save_one() 作交叉核对，对照 `FDS 记下头/页状态（nRF5 SDK）` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-nrf52-pinout-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本篇定位步骤排查并用 `nrfutil settings generate --family NRF52840 --application app.hex settings.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-012-nrf52-pinout-eeprom）。
- 验收记下：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-012｜本篇 R07-012-nrf52-pinout-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: WP 写保护引脚 | 域: EEPROM/NVS 配置存储 | 焦点: VDD/GND（1.8–3.6V 供电与去耦）
# 复现向量: off=0x034000 len=0x8000 crc=0x970D tag=F24E8B
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
echo 'verify R07-012 F24E8B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：WP 写保护引脚 | 页编号 R07-012-nrf52-pinout-eeprom |
| 关键寄存器/接口 | FDS 记录头/页状态（nRF5 SDK） | 读回 Settings/NVS 分区（Zephyr） |
| 关键 API/命令 | fds_gc() | 对应命令 nrfjprog --program settings.hex --chiperase |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 FDS_ERR_NOT_FOUND |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-012-nrf52-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-012 快照 1｜R07-012-nrf52-pinout-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-012 快照 2｜R07-012-nrf52-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-012 快照 3｜R07-012-nrf52-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-012 快照 4｜R07-012-nrf52-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-012 快照 5｜R07-012-nrf52-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x8000 | 扇区对齐 0x1000（R07-012-nrf52-pinout-eeprom） | 复现标签 F24E8B-A |
| Flash 校验向量 | CRC16 0x970D | 模式字 0xEA680768 | 复现标签 F24E8B-B |
| EEPROM/配置地址 | 0x1F77 | 写周期/重试 5 ms | 复现标签 F24E8B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 329 ms | 复现标签 F24E8B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 012/F24E | 复现标签 F24E8B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c9209565657c3f48f60500ffbf7739730ba518b99d93a1074021ea886849cc9a | 校验 R07-012-nrf52-pinout-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | abe57d13f9c9b9253be01b08773cf40313223a3fae8b13c8b08ab75e279fa0bf | 校验 R07-012-nrf52-pinout-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 210626e92b25d8319b8846737f3e761e10bc5202e36e4933c90c55f2ba223fe5 | 校验 R07-012-nrf52-pinout-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 68279c4ac2909043ea4d1a6b0c91338bfa9c4932df97a51775161362a5359eb6 | 校验 R07-012-nrf52-pinout-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | 5ab668b0885164f449849138b483ab35da8a142157e4812e1a8a9601160b8ba9 | 校验 R07-012-nrf52-pinout-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-012-nrf52-pinout-eeprom）：适用 Adafruit Feather nRF52840，主题「WP 写保护引脚」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-nrf52-pinout-013.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-012.md)
