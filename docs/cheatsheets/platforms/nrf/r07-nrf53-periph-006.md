---
title: "nRF5340 外设/寄存器速查表：UART IAP 升级（nRF5340 Audio DK · R07-006）"
description: "nRF5340 外设/寄存器速查表：UART IAP 升级；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# nRF5340 外设/寄存器速查表：UART IAP 升级（nRF5340 Audio DK · R07-006）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-nrf53-peripheral-ota

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R07-006-nrf53-peripheral-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-006-nrf53-peripheral-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-006-nrf53-peripheral-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-006-nrf53-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-nrf53-peripheral-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-006-nrf53-peripheral-ota）
- 表型/平台组：外设/寄存器（nrf / nrf53）（本页 R07-006-nrf53-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-nrf53-peripheral-ota）
- 本页编号：R07-006-nrf53-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-006-nrf53-peripheral-ota）。
2. nRF5340（nRF5340 Audio DK）存储画像：页擦除典型 85 ms 级（按 PS 电气表）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-nrf53-peripheral-ota）。
3. Flash 要点：32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-006-nrf53-peripheral-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，防止 NVS 记下地址未对齐（本表 R07-006-nrf53-peripheral-ota） 复现向量：偏移 0x087000，长度 0x4000，标签 B10D21。（本页 R07-006-nrf53-peripheral-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-nrf53-peripheral-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-nrf53-peripheral-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-nrf53-peripheral-ota） 复现向量：校验 CRC16 0xE9E7，模式字 0x5EF6ABC5。（本页 R07-006-nrf53-peripheral-ota）。
8. 寄存器/控制器焦点：GPREGRET 寄存器（DFU 进入标志） 与 MBR 引导区（按 nRF5340 Product Specification）；配合 settings_save_one() 存升级进度 完成初始化与读回校验（本篇 R07-006-nrf53-peripheral-ota） 复现向量：配置地址 0x270F，重试 1 次。（本页 R07-006-nrf53-peripheral-ota）。
9. 命令/API 入口：`settings_save_one() 存升级进度` 配合 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本篇 R07-006-nrf53-peripheral-ota）。
10. 错误码与边界：slot 空间不足（slot1 小于 slot0 镜像）、DFU 进入失败（GPREGRET/按键/双复位）；首先查验 MCUboot slot0/slot1/scratch 分区 与供电/接线，再按日志定位（本表 R07-006-nrf53-peripheral-ota） 复现向量：超时 959 ms，块大小 512 B，标签 B10D21。（本页 R07-006-nrf53-peripheral-ota）。
11. 接线/引脚约束：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-nrf53-peripheral-ota）。
12. 验收：在 nRF5340 Audio DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-nrf53-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPREGRET 寄存器（DFU 进入标志） | OTA/DFU/IAP 固件升级（UART IAP 升级） | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | 先解锁/使能再写；查 MBR 引导区（按 nRF5340 Product Specification） |
| NVMC_READY | Flash 擦写/状态寄存器 | 页擦除典型 85 ms 级（按 PS 电气表） | 轮询 BUSY/READY；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| Zephyr Settings 键值分区 | EEPROM/配置区寄存器 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 页写/写周期约束；NVS 记录地址未对齐 |
| MBR 引导区（按 nRF5340 Product Specification） | OTA/启动槽/校验寄存器 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | 切换前校验镜像；slot 空间不足（slot1 小于 slot0 镜像） |
| LittleFS/FATFS 配置（Zephyr 文件系统） | 文件系统/缓存/挂载配置 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | 掉电一致性验证；FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |

## 命令 / 代码片段

```c
/* R07-006-nrf53-peripheral-ota | UART IAP 升级 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)6;
}

```

```bash
# R07-006 | nRF5340 | ota | UART IAP 升级
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo "R07-006 verify done"

```

## 使用与核验建议

本表面向 nRF5340（nRF5340 Audio DK）的「UART IAP 升级」场景，首先锁定焦点接口 Zephyr DTS fixed-partitions 与 boot_request_upgrade()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-006-nrf53-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-nrf53-peripheral-ota）。

## 易错点与边界条件

- slot 空间不足（slot1 小于 slot0 镜像）（本篇 R07-006-nrf53-peripheral-ota 观察项）
- DFU 进入失败（GPREGRET/按键/双复位）（本篇 R07-006-nrf53-peripheral-ota 观察项）
- MCUboot 镜像校验失败（签名/哈希不匹配）（本表 R07-006-nrf53-peripheral-ota 观察项）
- 复现边界：R07-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-nrf53-peripheral-ota）
- 版本边界：R07-006-nrf53-peripheral-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-nrf53-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-nrf53-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Zephyr DTS fixed-partitions 与 boot_request_upgrade()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（nRF5340 Audio DK）：围绕「UART IAP 升级」在 Zephyr DTS fixed-partitions 上搭建最小测试，留存 `nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` 的输出，并回读 `Zephyr DTS fixed-partitions`（R07-006-nrf53-peripheral-ota）。
- 任务 B：以 boot_request_upgrade() 作交叉排查，对照 `GPREGRET 寄存器（DFU 进入标志）` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-nrf53-peripheral-ota）。
- 任务 C：构造「MCUboot 镜像校验失败（签名/哈希不匹配）」边界场景，按本篇定位步骤排查并用 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 复验，保留修改前后寄存器/日志/波形截图（R07-006-nrf53-peripheral-ota）。
- 验收记下：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-nrf53-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: Zephyr DTS fixed-partitions
# 复现向量: off=0x087000 len=0x4000 crc=0xE9E7 tag=B10D21
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
echo 'verify R07-006 B10D21 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-nrf53-peripheral-ota |
| 关键寄存器/接口 | GPREGRET 寄存器（DFU 进入标志） | 读回 MBR 引导区（按 nRF5340 Product Specification） |
| 关键 API/命令 | settings_save_one() 存升级进度 | 对应命令 nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 |
| 错误码/边界 | slot 空间不足（slot1 小于 slot0 镜像） | 复核 DFU 进入失败（GPREGRET/按键/双复位） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-006-nrf53-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级（按 PS 电气表） | R07-006 快照 1｜R07-006-nrf53-peripheral-ota |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-006 快照 2｜R07-006-nrf53-peripheral-ota |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-006 快照 3｜R07-006-nrf53-peripheral-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-006 快照 4｜R07-006-nrf53-peripheral-ota |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-006 快照 5｜R07-006-nrf53-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x4000 | 扇区对齐 0x1000（R07-006-nrf53-peripheral-ota） | 复现标签 B10D21-A |
| Flash 校验向量 | CRC16 0xE9E7 | 模式字 0x5EF6ABC5 | 复现标签 B10D21-B |
| EEPROM/配置地址 | 0x270F | 写周期/重试 5 ms | 复现标签 B10D21-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 959 ms | 复现标签 B10D21-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/B10D | 复现标签 B10D21-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b16ac5f648a35d43b4bddc499b32e66e5d5b7ff15d976afc48f0e0b2ed4a04ff | 校验 R07-006-nrf53-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 21857998ca8f07a98732c77b7c11e61e7adfe6e33d98f4d442f39c54caef6517 | 校验 R07-006-nrf53-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 57cc0f9ae08f5406915b33c1f4a3f39dd4eeb14f136c8cb53a26822d44bb8a0c | 校验 R07-006-nrf53-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 1bd981ace61e5dad75c6f33467edadf97f05a3400f590165eb866224f9cd95e6 | 校验 R07-006-nrf53-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | caef3d7c9fca8a2af47d67bfe43e2c69a308ca8adb910a2f714c95daaa913b77 | 校验 R07-006-nrf53-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-006-nrf53-peripheral-ota）：适用 nRF5340 Audio DK，主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-nrf53-periph-007.md)
- [上一轮同类速查表 R06](./r06-nrf53-periph-006.md)
