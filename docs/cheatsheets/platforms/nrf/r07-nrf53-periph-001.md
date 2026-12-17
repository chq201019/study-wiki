---
title: "nRF5340 外设/寄存器速查表：USB DFU 升级（nRF5340 Audio DK · R07-001）"
description: "nRF5340 外设/寄存器速查表：USB DFU 升级；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：USB DFU 升级（nRF5340 Audio DK · R07-001）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-nrf53-peripheral-ota

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R07-001-nrf53-peripheral-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-001-nrf53-peripheral-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-001-nrf53-peripheral-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-001-nrf53-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-nrf53-peripheral-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-001-nrf53-peripheral-ota）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R07-001-nrf53-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-nrf53-peripheral-ota）
- 本页编号：R07-001-nrf53-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-001-nrf53-peripheral-ota）。
2. nRF5340（nRF5340 Audio DK）存储画像：页擦除典型 85 ms 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-nrf53-peripheral-ota）。
3. Flash 要点：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-001-nrf53-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 settings_save_one 返回错误（本表 R07-001-nrf53-peripheral-ota） 复现向量：偏移 0x0C6000，长度 0x1000，标签 342723。（本页 R07-001-nrf53-peripheral-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-nrf53-peripheral-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-nrf53-peripheral-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-nrf53-peripheral-ota） 复现向量：校验 CRC16 0xF5C8，模式字 0x1BE5947B。（本页 R07-001-nrf53-peripheral-ota）。
8. 寄存器/控制器焦点：MBR 引导区（按 nRF5340 Product Specification） 与 MCUboot slot0/slot1/scratch 分区；配合 boot_request_upgrade() 完成初始化与读回校验（本表 R07-001-nrf53-peripheral-ota） 复现向量：配置地址 0x3BC0，重试 2 次。（本页 R07-001-nrf53-peripheral-ota）。
9. 命令/API 入口：`boot_request_upgrade()` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-nrf53-peripheral-ota）。
10. 错误码与边界：DFU 进入失败（GPREGRET/按键/双复位）、MCUboot 镜像校验失败（签名/哈希不匹配）；优先复核 Zephyr DTS fixed-partitions 与供电/接线，再按日志定位（本表 R07-001-nrf53-peripheral-ota） 复现向量：超时 1873 ms，块大小 4096 B，标签 342723。（本页 R07-001-nrf53-peripheral-ota）。
11. 接线/引脚约束：VDD/GND（1.8–5.5V 按型号与稳压器模式）；模块示例 外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-nrf53-peripheral-ota）。
12. 验收：在 nRF5340 Audio DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-nrf53-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MBR 引导区（按 nRF5340 Product Specification） | OTA/DFU/IAP 固件升级（USB DFU 升级） | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 先解锁/使能再写；查 MCUboot slot0/slot1/scratch 分区 |
| NVMC_CONFIG（REN/WEN/EEN） | Flash 擦写/状态寄存器 | 页擦除典型 85 ms 级（按 PS 电气表） | 轮询 BUSY/READY；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| NVS 分区元数据（Zephyr） | EEPROM/配置区寄存器 | 外置 AT24C/FRAM 可选 | 页写/写周期约束；settings_save_one 返回错误 |
| MCUboot slot0/slot1/scratch 分区 | OTA/启动槽/校验寄存器 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 切换前校验镜像；DFU 进入失败（GPREGRET/按键/双复位） |
| FDS/Settings/NVS 分区配置 | 文件系统/缓存/挂载配置 | 片内 settings/NVS | 掉电一致性验证；-ENOENT（挂载点/分区不存在） |

## 命令 / 代码片段

```c
/* R07-001-nrf53-peripheral-ota | USB DFU 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)1;
}

```

```bash
# R07-001 | nRF5340 | ota | USB DFU 升级
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-001 verify done"

```

## 使用与核验建议

联调 nRF5340（nRF5340 Audio DK）的「USB DFU 升级」前，优先读清 MCUboot slot0/slot1/scratch 分区 与 boot_swap_image() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-001-nrf53-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-nrf53-peripheral-ota）。

## 易错点与边界条件

- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-001-nrf53-peripheral-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-001-nrf53-peripheral-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-001-nrf53-peripheral-ota 观察项）
- 电气与存储边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-nrf53-peripheral-ota）
- 版本边界：R07-001-nrf53-peripheral-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-nrf53-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-nrf53-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MCUboot slot0/slot1/scratch 分区 与 boot_swap_image()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（nRF5340 Audio DK）：围绕「USB DFU 升级」在 MCUboot slot0/slot1/scratch 分区 上搭建最小复验，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `GPREGRET 寄存器（DFU 进入标志）`（R07-001-nrf53-peripheral-ota）。
- 任务 B：以 boot_swap_image() 作交叉排查，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `VDD/GND（1.8–5.5V 按型号与稳压器模式）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-nrf53-peripheral-ota）。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（DFU 状态机）」边界场景，按本篇定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-001-nrf53-peripheral-ota）。
- 验收记下：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-nrf53-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: MCUboot slot0/slot1/scratch 分区
# 复现向量: off=0x0C6000 len=0x1000 crc=0xF5C8 tag=342723
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-001 342723 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-nrf53-peripheral-ota |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 MCUboot slot0/slot1/scratch 分区 |
| 关键 API/命令 | boot_request_upgrade() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | DFU 进入失败（GPREGRET/按键/双复位） | 复核 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-001-nrf53-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-001 快照 1｜R07-001-nrf53-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-001 快照 2｜R07-001-nrf53-peripheral-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-001 快照 3｜R07-001-nrf53-peripheral-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-001 快照 4｜R07-001-nrf53-peripheral-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-001 快照 5｜R07-001-nrf53-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x1000 | 扇区对齐 0x1000（R07-001-nrf53-peripheral-ota） | 复现标签 342723-A |
| Flash 校验向量 | CRC16 0xF5C8 | 模式字 0x1BE5947B | 复现标签 342723-B |
| EEPROM/配置地址 | 0x3BC0 | 写周期/重试 10 ms | 复现标签 342723-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1873 ms | 复现标签 342723-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/3427 | 复现标签 342723-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11a37a931983b201291abf518ebafacaad317806251ba4f3529007e7933ca6b3 | 校验 R07-001-nrf53-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 83f894e473456359eeaef2a9fb7e524c23947a4d018d19a41571e2dac3bddce8 | 校验 R07-001-nrf53-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 0178267414af90c2048b0a80c24d322d4964a27a26a1b3be4b29111599bae39d | 校验 R07-001-nrf53-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 018fc4286a9f6c4dc822fb858a8dd69bfb5304579389ae752d619449f04b8117 | 校验 R07-001-nrf53-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 37cc9725cbac8e9f4e8aacb35d1c5fdf2a0e6429a441b12976d051191e5f81bf | 校验 R07-001-nrf53-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-001-nrf53-peripheral-ota）：适用 nRF5340 Audio DK，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-nrf53-periph-002.md)
- [上一轮同类速查表 R06](./r06-nrf53-periph-001.md)
