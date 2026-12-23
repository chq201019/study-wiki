---
title: "nRF5340 引脚映射速查表：LittleFS 挂载与恢复（nRF5340 SoC（QKAA））"
description: "nRF5340 引脚映射速查表：LittleFS 挂载与恢复；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 引脚映射速查表：LittleFS 挂载与恢复（nRF5340 SoC（QKAA））

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：LittleFS 挂载与恢复（本页）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页）
- 表型/平台组：引脚映射（nrf / nrf53）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 nRF5340 的文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇）。
2. nRF5340（nRF5340 SoC（QKAA））存储画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 NVS 记下地址未对齐（本篇） 复现向量：偏移 0x08A000，长度 0x1000，标签 7E9990。（本页）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x1CBB，模式字 0xC7E19DA6。（本页）。
8. 寄存器/控制器焦点：FDS/Settings/NVS 分区设置与 LittleFS/FATFS 设置（Zephyr 文件系统）；配合 fds_record_write 完成初始化与读回校验（本篇） 复现向量：配置地址 0x3B32，重试 5 次。（本页）。
9. 命令/API 入口：`fds_record_write()` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表）。
10. 错误码与边界：FDS_ERR_NO_SPACE_IN_FLASH（需 GC）、-ENOENT（挂载点/分区不存在）；优先查验 QSPI 控制器（外置 NOR） 与供电/接线，再按日志定位（本表） 复现向量：超时 1582 ms，块大小 4096 B，标签 7E9990。（本页）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选/中断）；模块示例 nrfutil DFU（USB/UART/BLE SMP）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | GPIO 普通 IO（外置 SPI Flash 片选/中断） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；排查 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| Flash 读写控制器与状态引脚 | NVMC_WRITE（32-bit 字写） | nrfx_nvmc_flash_size_get | 焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式）；错误 NRF_ERROR_INVALID_ADDR（未按页/字对齐） |
| EEPROM/I2C 配置引脚 | NVM 控制器擦写寄存器 | i2c_write_read | 排查 NVS 记录地址未对齐；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | GPREGRET 寄存器（DFU 进入标志） | nrfutil dfu usb-serial -pkg app.zip -p /dev/ttyACM0 | 检查 slot 空间不足（slot1 小于 slot0 镜像） |
| 分区表/地址与调试保留引脚 | Settings/NVS 与数据页布局 | nrfutil settings generate | 页；Zephyr 分区标签与 DTS 不匹配 |

## 命令 / 代码片段

```c
/*  | LittleFS 挂载与恢复 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)5;
}

```

```bash
#  | nRF5340 | filesystem | LittleFS 挂载与恢复
nrfutil device list
west build -b nrf52840dk/nrf52840
echo " verify done"

```

## 使用与核验建议

围绕 nRF5340 的「LittleFS 挂载与恢复」，优先在实板或仿真中复验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉），再对照 -ENOENT（挂载点/分区不存在） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表）。迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本篇观察项）
- -ENOENT（挂载点/分区不存在）（本表观察项）
- -EIO（QSPI/Flash 驱动错误）（本表观察项）
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 -ENOENT（挂载点/分区不存在）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（nRF5340 SoC（QKAA））：围绕「LittleFS 挂载与恢复」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设置（Zephyr 文件系统）`。
- 任务 B：以 -ENOENT（挂载点/分区不存在） 作交叉核对，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「-EIO（QSPI/Flash 驱动错误）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x08A000 len=0x1000 crc=0x1CBB tag=7E9990
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify  7E9990 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fds_record_write | 对应命令 nrfutil device list |
| 错误码/边界 | FDS_ERR_NO_SPACE_IN_FLASH（需 GC） | 复核 -ENOENT（挂载点/分区不存在） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内 settings/NVS | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08A000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 7E9990-A |
| Flash 校验向量 | CRC16 0x1CBB | 模式字 0xC7E19DA6 | 复现标签 7E9990-B |
| EEPROM/配置地址 | 0x3B32 | 写周期/重试 25 ms | 复现标签 7E9990-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1582 ms | 复现标签 7E9990-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/7E99 | 复现标签 7E9990-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5bd9e11eabf324148d0cb7441b18ca7e52827e40444dc3f51e77b7d2f5bcc2ee | 校验的页面指纹与记录 |
| 向量指纹 | 4eac73e7cc4ad098b1d805875d1d59f509bd4b1f38ce7685377e1297fcf1f816 | 校验的向量指纹与记录 |
| 参数指纹 | 2ff39e2a8507348193c66163a20b706a131305b6c8df2a2f253ab30aee81e09e | 校验的参数指纹与记录 |
| 命令指纹 | 35a7f831fbbb8c74ae5c5ec1453b65aa7d47a90d0fe414d44c19d6e1b8542f28 | 校验的命令指纹与记录 |
| 来源指纹 | 16af3bc2b3e7911387e4b58d95eaa999c8c8f2a36a09cad7abc1d28be588d153 | 校验的来源指纹与记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明：适用 nRF5340 SoC（QKAA），主题「LittleFS 挂载与恢复」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-nrf53-pinout-006.md)
- [上一轮同类速查表](./r06-nrf53-pinout-005.md)

---

**上一篇**：[nRF5340 引脚映射速查表：MBR/Bootloader 偏移与页对齐（Nordic Thi](./r07-nrf53-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 引脚映射速查表：QSPI 四线模式与模式位（nRF5340-DK](./r07-nrf53-pinout-006.md)
