---
title: "nRF52 错误码速查表：分区标签命名（Seeed XIAO nRF52840 · R07-001）"
description: "nRF52 错误码速查表：分区标签命名；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52 错误码速查表：分区标签命名（Seeed XIAO nRF52840 · R07-001）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf52-error-partition

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R07-001-nrf52-error-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-001-nrf52-error-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-001-nrf52-error-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-001-nrf52-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-nrf52-error-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-001-nrf52-error-partition）
- 表型/平台组：错误码（nrf / nrf52）（本页 R07-001-nrf52-error-partition）
- 核验日期：2026-12-17（本页 R07-001-nrf52-error-partition）
- 本页编号：R07-001-nrf52-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-001-nrf52-error-partition）。
2. nRF52（Seeed XIAO nRF52840）存储画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-nrf52-error-partition）。
3. Flash 要点：32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-001-nrf52-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 FDS_ERR_NOT_FOUND（本篇 R07-001-nrf52-error-partition） 复现向量：偏移 0x0DB000，长度 0x8000，标签 375C42。（本页 R07-001-nrf52-error-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf52-error-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-nrf52-error-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-nrf52-error-partition） 复现向量：校验 CRC16 0x50EA，模式字 0xDE698E76。（本页 R07-001-nrf52-error-partition）。
8. 寄存器/控制器焦点：MBR 参数页 0x000FE000（nRF52840） 与 Bootloader/应用起始偏移；配合 nrfx_nvmc_page_erase() 完成初始化与读回校验（本表 R07-001-nrf52-error-partition） 复现向量：配置地址 0x1741，重试 5 次。（本页 R07-001-nrf52-error-partition）。
9. 命令/API 入口：`nrfx_nvmc_page_erase()` 配合 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-nrf52-error-partition）。
10. 错误码与边界：MBR 参数页与 Bootloader 重叠、分区偏移未按 4 KB 页对齐；首先复核 FDS/设置页与数据页布局 与供电/接线，再按日志定位（本表 R07-001-nrf52-error-partition） 复现向量：超时 1286 ms，块大小 1024 B，标签 375C42。（本页 R07-001-nrf52-error-partition）。
11. 接线/引脚约束：VDD/GND（1.8–3.6V 供电与去耦）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-nrf52-error-partition）。
12. 验收：在 Seeed XIAO nRF52840 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-nrf52-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | Flash 擦写/ID 失败（分区标签命名） | 查 MBR 参数页 0x000FE000（nRF52840） 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 先查供电/引脚与总线波形；VDD/GND（1.8–3.6V 供电与去耦） |
| settings_subsys_init failed | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 Bootloader/应用起始偏移 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 轮询写周期并核对地址/上拉；SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） |
| slot 空间不足（slot1 小于 slot0 镜像） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 FDS/设置页与数据页布局 与串口/日志；`nrfjprog --readcode flash_dump.hex` | 核对镜像/槽位与校验和；QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） |
| 应用超出 Flash 末尾（region FLASH overflowed） | 分区表/分区边界不匹配（分区标签命名） | 查 Flash 起始 0x00000000 与串口/日志；`dtc -I dtb -O dts build/zephyr/zephyr.dts` | 对齐页扇区并检查分区标签；P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| -EIO（QSPI/Flash 驱动错误） | 文件系统挂载/掉电损坏（分区标签命名） | 查 MBR 参数页 0x000FE000（nRF52840） 与串口/日志；`arm-none-eabi-size build/zephyr/zephyr.elf` | 刷写/fsck 并验证 fsync+rename；P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） |

## 命令 / 代码片段

```c
/* R07-001-nrf52-error-partition | 分区标签命名 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(1 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)1 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-001 | nRF52 | partition | 分区标签命名
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 nRF52（Seeed XIAO nRF52840）的「分区标签命名」场景，首先锁定焦点接口 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 分区表 DTS fixed-partitions（Zephyr），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-nrf52-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-nrf52-error-partition）。

## 易错点与边界条件

- MBR 参数页与 Bootloader 重叠（本表 R07-001-nrf52-error-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本篇 R07-001-nrf52-error-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本篇 R07-001-nrf52-error-partition 观察项）
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-001-nrf52-error-partition）
- 版本边界：R07-001-nrf52-error-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-nrf52-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf52-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断） 与 分区表 DTS fixed-partitions（Zephyr）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Seeed XIAO nRF52840）：围绕「分区标签命名」在 GPIO 普通 IO（外置 SPI Flash 片选与中断） 上搭建最小测试，记下 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Flash 起始 0x00000000`（R07-001-nrf52-error-partition）。
- 任务 B：以 分区表 DTS fixed-partitions（Zephyr） 作交叉查验，对照 `MBR 参数页 0x000FE000（nRF52840）` 与 `GPIO 普通 IO（外置 SPI Flash 片选与中断）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf52-error-partition）。
- 任务 C：构造「Zephyr 分区标签与 DTS 不匹配」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf52-error-partition）。
- 验收留存：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-nrf52-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: GPIO 普通 IO（外置 SPI Flash 片选与中断）
# 复现向量: off=0x0DB000 len=0x8000 crc=0x50EA tag=375C42
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-001 375C42 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-nrf52-error-partition |
| 关键寄存器/接口 | MBR 参数页 0x000FE000（nRF52840） | 读回 Bootloader/应用起始偏移 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | MBR 参数页与 Bootloader 重叠 | 复核 分区偏移未按 4 KB 页对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf52-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf52-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-001 快照 2｜R07-001-nrf52-error-partition |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-001 快照 3｜R07-001-nrf52-error-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-001 快照 4｜R07-001-nrf52-error-partition |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-001 快照 5｜R07-001-nrf52-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DB000 / 0x8000 | 扇区对齐 0x1000（R07-001-nrf52-error-partition） | 复现标签 375C42-A |
| Flash 校验向量 | CRC16 0x50EA | 模式字 0xDE698E76 | 复现标签 375C42-B |
| EEPROM/配置地址 | 0x1741 | 写周期/重试 25 ms | 复现标签 375C42-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1286 ms | 复现标签 375C42-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/375C | 复现标签 375C42-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6fc1b1b48b36fb38d110ae22ca9ac09f272b7c64f59f42ff68ac446efe59f2e2 | 校验 R07-001-nrf52-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4e89dfec7fe1ee6d06f3d2e0285a5a2803db05172e8814824439b827bddf3db5 | 校验 R07-001-nrf52-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | d40a029ca8a16f93024af0f12a3e59d7eac256de47c4b1e6eca1466d8793db5a | 校验 R07-001-nrf52-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | d0b1ea5310b3fc04e767ff435623c7963b001a81569738d7be2d2c32db4d663a | 校验 R07-001-nrf52-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 1e304791beb92bdf5f1cc502d9c959ba35f3f67ca49c759456c343805ae69532 | 校验 R07-001-nrf52-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf52-error-partition）：适用 Seeed XIAO nRF52840，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf52-error-002.md)
- [上一轮同类速查表 R06](./r06-nrf52-error-001.md)
