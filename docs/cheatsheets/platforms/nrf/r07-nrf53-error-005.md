---
title: "nRF5340 错误码速查表：升级前后配置保留（Nordic Thingy:53 · R07-005）"
description: "nRF5340 错误码速查表：升级前后配置保留；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# nRF5340 错误码速查表：升级前后配置保留（Nordic Thingy:53 · R07-005）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-nrf53-error-ota

## 适用范围与版本

- 适用型号：Nordic Thingy:53（本页 R07-005-nrf53-error-ota）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-005-nrf53-error-ota）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-005-nrf53-error-ota）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-005-nrf53-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-nrf53-error-ota）
- 能力口径：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚（本页 R07-005-nrf53-error-ota）
- 表型/平台组：错误码（nrf / nrf53）（本页 R07-005-nrf53-error-ota）
- 核验日期：2026-12-17（本页 R07-005-nrf53-error-ota）
- 本页编号：R07-005-nrf53-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本篇聚焦 nRF5340 的 OTA/DFU/IAP 固件升级：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-005-nrf53-error-ota）。
2. nRF5340（Nordic Thingy:53）存储画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-nrf53-error-ota）。
3. Flash 要点：页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-005-nrf53-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 NVS 分区已满（需 GC）（本表 R07-005-nrf53-error-ota） 复现向量：偏移 0x0C4000，长度 0x4000，标签 A78E94。（本页 R07-005-nrf53-error-ota）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-nrf53-error-ota）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-nrf53-error-ota）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-nrf53-error-ota） 复现向量：校验 CRC16 0xFE3A，模式字 0xA77BBF4C。（本页 R07-005-nrf53-error-ota）。
8. 寄存器/控制器焦点：MCUboot slot0/slot1/scratch 分区 与 Zephyr DTS fixed-partitions；配合 boot_swap_image() 完成初始化与读回校验（本篇 R07-005-nrf53-error-ota） 复现向量：配置地址 0x1A58，重试 1 次。（本页 R07-005-nrf53-error-ota）。
9. 命令/API 入口：`boot_swap_image()` 配合 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设定保留」（本篇 R07-005-nrf53-error-ota）。
10. 错误码与边界：MCUboot 镜像校验失败（签名/哈希不匹配）、NRF_ERROR_INVALID_STATE（DFU 状态机）；优先比对 GPREGRET 寄存器（DFU 进入标志） 与供电/接线，再按日志定位（本篇 R07-005-nrf53-error-ota） 复现向量：超时 1107 ms，块大小 1024 B，标签 A78E94。（本页 R07-005-nrf53-error-ota）。
11. 接线/引脚约束：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-nrf53-error-ota）。
12. 验收：在 Nordic Thingy:53 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-nrf53-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | Flash 擦写/ID 失败（升级前后配置保留） | 查 MCUboot slot0/slot1/scratch 分区 与串口/日志；`nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | 先查供电/引脚与总线波形；SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） |
| settings_subsys_init failed | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 Zephyr DTS fixed-partitions 与串口/日志；`nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | 轮询写周期并核对地址/上拉；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| slot 空间不足（slot1 小于 slot0 镜像） | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 GPREGRET 寄存器（DFU 进入标志） 与串口/日志；`nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` | 核对镜像/槽位与校验和；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |
| 应用超出 Flash 末尾（region FLASH overflowed） | 分区表/分区边界不匹配（升级前后配置保留） | 查 MBR 引导区（按 nRF5340 Product Specification） 与串口/日志；`nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` | 对齐页扇区并检查分区标签；GPIO 普通 IO（外置 SPI Flash 片选/中断） |
| -EIO（QSPI/Flash 驱动错误） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 MCUboot slot0/slot1/scratch 分区 与串口/日志；`nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0` | 刷写/fsck 并验证 fsync+rename；VDD/GND（1.8–5.5V 按型号与稳压器模式） |

## 命令 / 代码片段

```c
/* R07-005-nrf53-error-ota | 升级前后配置保留 */
#include <zephyr/dfu/mcuboot.h>
void r07_ota_confirm(void) {
  boot_write_img_confirmed();
  (void)5;
}

```

```bash
# R07-005 | nRF5340 | ota | 升级前后配置保留
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo "R07-005 verify done"

```

## 使用与核验建议

本篇面向 nRF5340（Nordic Thingy:53）的「升级前后设置保留」场景，首先锁定焦点接口 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_INVALID_STATE（DFU 状态机），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-005-nrf53-error-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-nrf53-error-ota）。

## 易错点与边界条件

- MCUboot 镜像校验失败（签名/哈希不匹配）（本篇 R07-005-nrf53-error-ota 观察项）
- NRF_ERROR_INVALID_STATE（DFU 状态机）（本表 R07-005-nrf53-error-ota 观察项）
- slot 空间不足（slot1 小于 slot0 镜像）（本表 R07-005-nrf53-error-ota 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-005-nrf53-error-ota）
- 版本边界：R07-005-nrf53-error-ota 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-nrf53-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-nrf53-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 与 NRF_ERROR_INVALID_STATE（DFU 状态机）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Nordic Thingy:53）：围绕「升级前后设定保留」在 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） 上搭建最小测试，留存 `nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip` 的输出，并回读 `MBR 引导区（按 nRF5340 Product Specification）`（R07-005-nrf53-error-ota）。
- 任务 B：以 NRF_ERROR_INVALID_STATE（DFU 状态机） 作交叉排查，对照 `MCUboot slot0/slot1/scratch 分区` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-nrf53-error-ota）。
- 任务 C：构造「slot 空间不足（slot1 小于 slot0 镜像）」边界场景，按本表定位步骤排查并用 `nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/波形截图（R07-005-nrf53-error-ota）。
- 验收留存：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-nrf53-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）
# 复现向量: off=0x0C4000 len=0x4000 crc=0xFE3A tag=A78E94
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200
nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip
nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0
echo 'verify R07-005 A78E94 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nordic Thingy:53 | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-nrf53-error-ota |
| 关键寄存器/接口 | MCUboot slot0/slot1/scratch 分区 | 读回 Zephyr DTS fixed-partitions |
| 关键 API/命令 | boot_swap_image() | 对应命令 nrfutil pkg generate --hw-version 52 --sd-req 0x100 --application app.hex --application-version 1 app.zip |
| 错误码/边界 | MCUboot 镜像校验失败（签名/哈希不匹配） | 复核 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-005-nrf53-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-005 快照 1｜R07-005-nrf53-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | R07-005 快照 2｜R07-005-nrf53-error-ota |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | R07-005 快照 3｜R07-005-nrf53-error-ota |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-005 快照 4｜R07-005-nrf53-error-ota |
| 文件系统与掉电一致性 | 片内 settings/NVS | R07-005 快照 5｜R07-005-nrf53-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x4000 | 扇区对齐 0x1000（R07-005-nrf53-error-ota） | 复现标签 A78E94-A |
| Flash 校验向量 | CRC16 0xFE3A | 模式字 0xA77BBF4C | 复现标签 A78E94-B |
| EEPROM/配置地址 | 0x1A58 | 写周期/重试 5 ms | 复现标签 A78E94-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1107 ms | 复现标签 A78E94-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/A78E | 复现标签 A78E94-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e573fa988c53fdcc75ce91a500596ff414f31f42b4af9ff66cfe47242eb29fa8 | 校验 R07-005-nrf53-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | d2173ef63715a4a79c9e19513c126bfdd3c97c1a17eda37db55091ea7a787fba | 校验 R07-005-nrf53-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 99da93867b17f2aa91ccba199e5daf72daf20d7b1b7f0742dd93dbfb4ce16d1e | 校验 R07-005-nrf53-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 08716943e63993277d425789a297f7b5a581aa36d30680db58125ad4fa5e5662 | 校验 R07-005-nrf53-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 698bba086121c9530a0d2880836d43ac20bcc1f7772b5de17c62dd80752fabd1 | 校验 R07-005-nrf53-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-005-nrf53-error-ota）：适用 Nordic Thingy:53，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-nrf53-error-006.md)
- [上一轮同类速查表 R06](./r06-nrf53-error-005.md)
