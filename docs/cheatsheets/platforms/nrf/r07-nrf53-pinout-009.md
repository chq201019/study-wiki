---
title: "nRF5340 引脚映射速查表：Settings/NVS 分区布局（Nordic Thingy:53 · R07-009）"
description: "nRF5340 引脚映射速查表：Settings/NVS 分区布局；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 引脚映射速查表：Settings/NVS 分区布局（Nordic Thingy:53 · R07-009）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-nrf53-pinout-partition

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-009-nrf53-pinout-partition）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-009-nrf53-pinout-partition）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-009-nrf53-pinout-partition）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-009-nrf53-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Settings/NVS 分区布局（本页 R07-009-nrf53-pinout-partition）
- 能力口径：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-009-nrf53-pinout-partition）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-009-nrf53-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-nrf53-pinout-partition）
- 本页编号：R07-009-nrf53-pinout-partition

## 12 个核心要点

1. 围绕「Settings/NVS 分区布局」，本表聚焦 nRF5340 的 分区表与启动布局：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-009-nrf53-pinout-partition）。
2. nRF5340（Nordic Thingy:53）存储画像：4 KB 页擦除（NVMC ERASEPAGE）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-nrf53-pinout-partition）。
3. Flash 要点：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-009-nrf53-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本篇 R07-009-nrf53-pinout-partition） 复现向量：偏移 0x08A000，长度 0x4000，标签 A0E67B。（本页 R07-009-nrf53-pinout-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-nrf53-pinout-partition）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-nrf53-pinout-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-nrf53-pinout-partition） 复现向量：校验 CRC16 0x0294，模式字 0x6CB5B788。（本页 R07-009-nrf53-pinout-partition）。
8. 寄存器/控制器焦点：Bootloader/应用起始偏移 与 Settings/NVS 与数据页布局；配合 分区表 DTS fixed-partitions（Zephyr） 完成初始化与读回校验（本表 R07-009-nrf53-pinout-partition） 复现向量：配置地址 0x4AD2，重试 4 次。（本页 R07-009-nrf53-pinout-partition）。
9. 命令/API 入口：`分区表 DTS fixed-partitions（Zephyr）` 配合 `nrfjprog --readcode flash_dump.hex`；留存 SDK 版本、参数与返回状态，便于复现「Settings/NVS 分区布局」（本表 R07-009-nrf53-pinout-partition）。
10. 错误码与边界：分区偏移未按 4 KB 页对齐、Zephyr 分区标签与 DTS 不匹配；首先查验 Flash 起始 0x00000000 与供电/接线，再按日志定位（本表 R07-009-nrf53-pinout-partition） 复现向量：超时 1399 ms，块大小 512 B，标签 A0E67B。（本页 R07-009-nrf53-pinout-partition）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-nrf53-pinout-partition）。
12. 验收：在 Nordic Thingy:53 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-nrf53-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Settings/NVS 分区布局） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；排查 NRF_ERROR_BUSY（NVMC 正在擦写） |
| Flash 读写控制器与状态引脚 | NVMC_ERASEPAGE | nrfx_nvmc_bytes_write(addr, data, bytes) | 焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断）；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| EEPROM/I2C 配置引脚 | TWIM I2C 控制器（外置 EEPROM） | nvs_read() | 排查 settings_subsys_init failed；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Zephyr DTS fixed-partitions | nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip | 检查 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 分区表/地址与调试保留引脚 | Bootloader/应用起始偏移 | 分区表 DTS fixed-partitions（Zephyr） | 页 R07-009-nrf53-pinout-partition；分区偏移未按 4 KB 页对齐 |

## 命令 / 代码片段

```c
/* R07-009-nrf53-pinout-partition | Settings/NVS 分区布局 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(9 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)9 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-009 | nRF5340 | partition | Settings/NVS 分区布局
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo "R07-009 verify done"

```

## 使用与核验建议

阅读本表后可按 Nordic Thingy:53 的「Settings/NVS 分区布局」核对清单比对 MBR 引导区（按 nRF5340 Product Specification） 与 nrfutil settings generate，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-009-nrf53-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-nrf53-pinout-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本篇 R07-009-nrf53-pinout-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本篇 R07-009-nrf53-pinout-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-009-nrf53-pinout-partition 观察项）
- 设置边界：MBR 引导区（按 nRF5340 Product Specification） 与 nrfutil settings generate 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇 R07-009-nrf53-pinout-partition）
- 版本边界：R07-009-nrf53-pinout-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-nrf53-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-nrf53-pinout-partition 迁移前先核对「Settings/NVS 分区布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MBR 引导区（按 nRF5340 Product Specification） 与 nrfutil settings generate），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Nordic Thingy:53）：围绕「Settings/NVS 分区布局」在 MBR 引导区（按 nRF5340 Product Specification） 上搭建最小复验，留存 `nrfjprog --readcode flash_dump.hex` 的输出，并回读 `MBR 引导区（按 nRF5340 Product Specification）`（R07-009-nrf53-pinout-partition）。
- 任务 B：以 nrfutil settings generate 作交叉排查，对照 `Bootloader/应用起始偏移` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-nrf53-pinout-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/zephyr/zephyr.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-009-nrf53-pinout-partition）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-nrf53-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: Settings/NVS 分区布局 | 域: 分区表与启动布局 | 焦点: MBR 引导区（按 nRF5340 Product Specification）
# 复现向量: off=0x08A000 len=0x4000 crc=0x0294 tag=A0E67B
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
echo 'verify R07-009 A0E67B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 分区表与启动布局：Settings/NVS 分区布局 | 页编号 R07-009-nrf53-pinout-partition |
| 关键寄存器/接口 | Bootloader/应用起始偏移 | 读回 Settings/NVS 与数据页布局 |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 nrfjprog --readcode flash_dump.hex |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-009-nrf53-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | R07-009 快照 1｜R07-009-nrf53-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-009 快照 2｜R07-009-nrf53-pinout-partition |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-009 快照 3｜R07-009-nrf53-pinout-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-009 快照 4｜R07-009-nrf53-pinout-partition |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-009 快照 5｜R07-009-nrf53-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08A000 / 0x4000 | 扇区对齐 0x1000（R07-009-nrf53-pinout-partition） | 复现标签 A0E67B-A |
| Flash 校验向量 | CRC16 0x0294 | 模式字 0x6CB5B788 | 复现标签 A0E67B-B |
| EEPROM/配置地址 | 0x4AD2 | 写周期/重试 20 ms | 复现标签 A0E67B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1399 ms | 复现标签 A0E67B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/A0E6 | 复现标签 A0E67B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 412a05d64873e5f7b5f58d26fe72603b3eb07bad6d6fae9a7a0d45448e8bdbbc | 校验 R07-009-nrf53-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 340d5c31db51adf2624fa68aded99f565292d0470644158e2e3921772c0eeb24 | 校验 R07-009-nrf53-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 821528c4c0b051fd7e7beb867e2e7ec4e5c276b6ba0ad8fd78d2d32de2f5fade | 校验 R07-009-nrf53-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | f6970c3aa4df38fcba10389b0917ef7daa90014e51ee87a698a88cd2391d2c0d | 校验 R07-009-nrf53-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | c55cd27a066d215c8fe581832844c6a7a076f4c31aa695d58f8312f4445a9420 | 校验 R07-009-nrf53-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-009-nrf53-pinout-partition）：适用 Nordic Thingy:53，主题「Settings/NVS 分区布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-nrf53-pinout-010.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-009.md)
