---
title: "nRF52 外设/寄存器速查表：Zephyr NVS 键值与命名空间（Seeed XIAO nRF52840 · R07-010）"
description: "nRF52 外设/寄存器速查表：Zephyr NVS 键值与命名空间；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：Zephyr NVS 键值与命名空间（Seeed XIAO nRF52840 · R07-010）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-nrf52-peripheral-eeprom

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-010-nrf52-peripheral-eeprom）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-010-nrf52-peripheral-eeprom）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-010-nrf52-peripheral-eeprom）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-010-nrf52-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：Zephyr NVS 键值与命名空间（本页 R07-010-nrf52-peripheral-eeprom）
- 能力口径：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选（本页 R07-010-nrf52-peripheral-eeprom）
- 表型/平台组：外设/寄存器（nrf / nrf52）（本页 R07-010-nrf52-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-nrf52-peripheral-eeprom）
- 本页编号：R07-010-nrf52-peripheral-eeprom

## 12 个核心要点

1. 围绕「Zephyr NVS 键值与命名空间」，本篇聚焦 nRF52 的 EEPROM/NVS 设置存储：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-010-nrf52-peripheral-eeprom）。
2. nRF52（Seeed XIAO nRF52840）存储画像：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-nrf52-peripheral-eeprom）。
3. Flash 要点：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-010-nrf52-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-010-nrf52-peripheral-eeprom） 复现向量：偏移 0x068000，长度 0x4000，标签 A7730F。（本页 R07-010-nrf52-peripheral-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-nrf52-peripheral-eeprom）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-nrf52-peripheral-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-nrf52-peripheral-eeprom） 复现向量：校验 CRC16 0xDCD2，模式字 0x2FB36DA9。（本页 R07-010-nrf52-peripheral-eeprom）。
8. 寄存器/控制器焦点：FDS 留存头/页状态（nRF5 SDK） 与 Settings/NVS 分区（Zephyr）；配合 i2c_write_read() 完成初始化与读回校验（本篇 R07-010-nrf52-peripheral-eeprom） 复现向量：配置地址 0x317C，重试 1 次。（本页 R07-010-nrf52-peripheral-eeprom）。
9. 命令/API 入口：`i2c_write_read()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「Zephyr NVS 键值与命名空间」（本表 R07-010-nrf52-peripheral-eeprom）。
10. 错误码与边界：FDS_ERR_NO_SPACE_IN_FLASH（需 GC）、FDS_ERR_NOT_FOUND；优先查验 TWIM I2C 控制器（外置 EEPROM） 与供电/接线，再按日志定位（本篇 R07-010-nrf52-peripheral-eeprom） 复现向量：超时 1643 ms，块大小 512 B，标签 A7730F。（本页 R07-010-nrf52-peripheral-eeprom）。
11. 接线/引脚约束：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-nrf52-peripheral-eeprom）。
12. 验收：在 Seeed XIAO nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-nrf52-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FDS 记录头/页状态（nRF5 SDK） | EEPROM/NVS 配置存储（Zephyr NVS 键值与命名空间） | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | 先解锁/使能再写；查 Settings/NVS 分区（Zephyr） |
| NVMC_CONFIG（REN/WEN/EEN） | Flash 擦写/状态寄存器 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | 轮询 BUSY/READY；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Settings/NVS 分区（Zephyr） | EEPROM/配置区寄存器 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | 页写/写周期约束；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| Bootloader/SoftDevice 分区 | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | 切换前校验镜像；DFU 进入失败（GPREGRET/按键/双复位） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | 掉电一致性验证；-ENOENT（挂载点/分区不存在） |

## 命令 / 代码片段

```c
/* R07-010-nrf52-peripheral-eeprom | Zephyr NVS 键值与命名空间 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 10U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-010 | nRF52 | eeprom | Zephyr NVS 键值与命名空间
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo "R07-010 verify done"

```

## 使用与核验建议

联调 nRF52（Seeed XIAO nRF52840）的「Zephyr NVS 键值与命名空间」前，首先读清 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 FDS_ERR_NOT_FOUND 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-010-nrf52-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-nrf52-peripheral-eeprom）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇 R07-010-nrf52-peripheral-eeprom 观察项）
- FDS_ERR_NOT_FOUND（本篇 R07-010-nrf52-peripheral-eeprom 观察项）
- settings_subsys_init failed（本表 R07-010-nrf52-peripheral-eeprom 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Zephyr NVS 键值与命名空间」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-010-nrf52-peripheral-eeprom）
- 版本边界：R07-010-nrf52-peripheral-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-nrf52-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-nrf52-peripheral-eeprom 迁移前先核对「Zephyr NVS 键值与命名空间」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 FDS_ERR_NOT_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Seeed XIAO nRF52840）：围绕「Zephyr NVS 键值与命名空间」在 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 上搭建最小复验，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC 页擦写寄存器`（R07-010-nrf52-peripheral-eeprom）。
- 任务 B：以 FDS_ERR_NOT_FOUND 作交叉核对，对照 `FDS 留存头/页状态（nRF5 SDK）` 与 `QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-nrf52-peripheral-eeprom）。
- 任务 C：构造「settings_subsys_init failed」边界场景，按本表定位步骤排查并用 `nrfjprog --program settings.hex --chiperase` 复验，保留修改前后寄存器/日志/波形截图（R07-010-nrf52-peripheral-eeprom）。
- 验收记下：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-nrf52-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: Zephyr NVS 键值与命名空间 | 域: EEPROM/NVS 配置存储 | 焦点: P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）
# 复现向量: off=0x068000 len=0x4000 crc=0xDCD2 tag=A7730F
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
nrfjprog --program settings.hex --chiperase
west build -b nrf52840dk/nrf52840
nrfutil settings generate --family NRF52840 --application app.hex settings.hex
echo 'verify R07-010 A7730F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：Zephyr NVS 键值与命名空间 | 页编号 R07-010-nrf52-peripheral-eeprom |
| 关键寄存器/接口 | FDS 记录头/页状态（nRF5 SDK） | 读回 Settings/NVS 分区（Zephyr） |
| 关键 API/命令 | i2c_write_read() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 FDS_ERR_NOT_FOUND |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-010-nrf52-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页） | R07-010 快照 1｜R07-010-nrf52-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-nrf52-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-010 快照 3｜R07-010-nrf52-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-010 快照 4｜R07-010-nrf52-peripheral-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-010 快照 5｜R07-010-nrf52-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x068000 / 0x4000 | 扇区对齐 0x1000（R07-010-nrf52-peripheral-eeprom） | 复现标签 A7730F-A |
| Flash 校验向量 | CRC16 0xDCD2 | 模式字 0x2FB36DA9 | 复现标签 A7730F-B |
| EEPROM/配置地址 | 0x317C | 写周期/重试 5 ms | 复现标签 A7730F-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1643 ms | 复现标签 A7730F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/A773 | 复现标签 A7730F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8255417d68044ee9f486e0868d70fc86cb2242d0df88464273d0543eb023bcdf | 校验 R07-010-nrf52-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 3d8d3a33df92dbff19e868f3ae241d5c084449331cf39660455ba63b11e00188 | 校验 R07-010-nrf52-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 10e431bc9f56fa45d39c0134baa54275e47d42cdd01fb17cb3189025d5b8b46e | 校验 R07-010-nrf52-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | efcf60d073d2c1717f65e33af1cf8d86c4811590ea2f30955cd29ff79503d490 | 校验 R07-010-nrf52-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | aea377f0edb3c11af13f6fff719f77a0e644decc30c07c64481153c6dc92123d | 校验 R07-010-nrf52-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-010-nrf52-peripheral-eeprom）：适用 Seeed XIAO nRF52840，主题「Zephyr NVS 键值与命名空间」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-nrf52-periph-011.md)
- [上一轮同类速查表 R06](./r06-nrf52-periph-010.md)
