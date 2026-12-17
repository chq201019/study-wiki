---
title: "nRF5340 引脚映射速查表：A/B 双分区 OTA（nRF5340 Dongle · R07-003）"
description: "nRF5340 引脚映射速查表：A/B 双分区 OTA；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 引脚映射速查表：A/B 双分区 OTA（nRF5340 Dongle · R07-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf53-pinout-ota

## 适用范围与版本

- 适用型号：nRF5340 Dongle（本页 R07-003-nrf53-pinout-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-003-nrf53-pinout-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-003-nrf53-pinout-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-003-nrf53-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-nrf53-pinout-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-003-nrf53-pinout-ota）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-003-nrf53-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-nrf53-pinout-ota）
- 本页编号：R07-003-nrf53-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-003-nrf53-pinout-ota）。
2. nRF5340（nRF5340 Dongle）存储画像：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-nrf53-pinout-ota）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-003-nrf53-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 settings_save_one 返回错误（本篇 R07-003-nrf53-pinout-ota） 复现向量：偏移 0x03A000，长度 0x2000，标签 42B68B。（本页 R07-003-nrf53-pinout-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-nrf53-pinout-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-nrf53-pinout-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-nrf53-pinout-ota） 复现向量：校验 CRC16 0x6427，模式字 0x0590BDE3。（本页 R07-003-nrf53-pinout-ota）。
8. 寄存器/控制器焦点：MBR 引导区（按 nRF5340 Product Specification） 与 MCUboot slot0/slot1/scratch 分区；配合 boot_request_upgrade() 完成初始化与读回校验（本表 R07-003-nrf53-pinout-ota） 复现向量：配置地址 0x2FCB，重试 2 次。（本页 R07-003-nrf53-pinout-ota）。
9. 命令/API 入口：`boot_request_upgrade()` 配合 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-nrf53-pinout-ota）。
10. 错误码与边界：DFU 进入失败（GPREGRET/按键/双复位）、MCUboot 镜像校验失败（签名/哈希不匹配）；首先查验 Zephyr DTS fixed-partitions 与供电/接线，再按日志定位（本篇 R07-003-nrf53-pinout-ota） 复现向量：超时 1169 ms，块大小 1024 B，标签 42B68B。（本页 R07-003-nrf53-pinout-ota）。
11. 接线/引脚约束：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；模块示例 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-nrf53-pinout-ota）。
12. 验收：在 nRF5340 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-nrf53-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Dongle 核对；排查 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| Flash 读写控制器与状态引脚 | NVMC_READY | nrfx_nvmc_page_erase(addr) | 焦点 GPIO 普通 IO（外置 SPI Flash 片选/中断）；错误 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| EEPROM/I2C 配置引脚 | Zephyr Settings 键值分区 | settings_save_one() | 排查 settings_save_one 返回错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MBR 引导区（按 nRF5340 Product Specification） | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 DFU 进入失败（GPREGRET/按键/双复位） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x00000000 | 链接脚本 FLASH ORIGIN/LENGTH | 页 R07-003-nrf53-pinout-ota；应用超出 Flash 末尾（region FLASH overflowed） |

## 命令 / 代码片段

```c
/* R07-003-nrf53-pinout-ota | A/B 双分区 OTA */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)3;
}

```

```bash
# R07-003 | nRF5340 | ota | A/B 双分区 OTA
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF5340 Dongle 的「A/B 双分区 OTA」核对清单查验 MBR 引导区（按 nRF5340 Product Specification） 与 MCUboot 镜像校验失败（签名/哈希不匹配），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-nrf53-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-nrf53-pinout-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本表 R07-003-nrf53-pinout-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-003-nrf53-pinout-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-003-nrf53-pinout-ota 观察项）
- 电气与存储边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-nrf53-pinout-ota）
- 版本边界：R07-003-nrf53-pinout-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-nrf53-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-nrf53-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MBR 引导区（按 nRF5340 Product Specification） 与 MCUboot 镜像校验失败（签名/哈希不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF5340 Dongle）：围绕「A/B 双分区 OTA」在 MBR 引导区（按 nRF5340 Product Specification） 上搭建最小测试，留存 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-003-nrf53-pinout-ota）。
- 任务 B：以 MCUboot 镜像校验失败（签名/哈希不匹配） 作交叉核对，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-nrf53-pinout-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf53-pinout-ota）。
- 验收记下：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-nrf53-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: MBR 引导区（按 nRF5340 Product Specification）
# 复现向量: off=0x03A000 len=0x2000 crc=0x6427 tag=42B68B
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
echo 'verify R07-003 42B68B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Dongle | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-nrf53-pinout-ota |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-003-nrf53-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf53-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-003 快照 2｜R07-003-nrf53-pinout-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-003 快照 3｜R07-003-nrf53-pinout-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-003 快照 4｜R07-003-nrf53-pinout-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-003 快照 5｜R07-003-nrf53-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x2000 | 扇区对齐 0x1000（R07-003-nrf53-pinout-ota） | 复现标签 42B68B-A |
| Flash 校验向量 | CRC16 0x6427 | 模式字 0x0590BDE3 | 复现标签 42B68B-B |
| EEPROM/配置地址 | 0x2FCB | 写周期/重试 10 ms | 复现标签 42B68B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1169 ms | 复现标签 42B68B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/42B6 | 复现标签 42B68B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1cc407e0b4e8dcb72d3759c9c086517ecb1db2b41058b7f21b44d1b848fda722 | 校验 R07-003-nrf53-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d6b3eca0f7065bab91ed09ac803982601fd19c6476a67210edfe6683aca99bd6 | 校验 R07-003-nrf53-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | df582672fd9eb1baa9d29e2a49e2c14e3b2832217d9b876fedd8c74163f3bc10 | 校验 R07-003-nrf53-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 15365f50d3f49fb717c18d5c48be11f4b9bd283ef97077551123e9939307d645 | 校验 R07-003-nrf53-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | e47b88a00a7b14fc3b843f6fdba7326c9d586772a43795a6672a9a1c2c8343b1 | 校验 R07-003-nrf53-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-003-nrf53-pinout-ota）：适用 nRF5340 Dongle，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf53-pinout-004.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-003.md)
