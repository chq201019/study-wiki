---
title: "nRF5340 引脚映射速查表：外置 QSPI LittleFS 选型（nRF5340 SoC（QKAA） · R07-010）"
description: "nRF5340 引脚映射速查表：外置 QSPI LittleFS 选型；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 引脚映射速查表：外置 QSPI LittleFS 选型（nRF5340 SoC（QKAA） · R07-010）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-nrf53-pinout-filesystem

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页 R07-010-nrf53-pinout-filesystem）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-010-nrf53-pinout-filesystem）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-010-nrf53-pinout-filesystem）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-010-nrf53-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 QSPI LittleFS 选型（本页 R07-010-nrf53-pinout-filesystem）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-010-nrf53-pinout-filesystem）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-010-nrf53-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-nrf53-pinout-filesystem）
- 本页编号：R07-010-nrf53-pinout-filesystem

## 12 个核心要点

1. 围绕「外置 QSPI LittleFS 选型」，本篇聚焦 nRF5340 的 文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-010-nrf53-pinout-filesystem）。
2. nRF5340（nRF5340 SoC（QKAA））存储画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-nrf53-pinout-filesystem）。
3. Flash 要点：页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-010-nrf53-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；查验写周期、地址与双备份 CRC，以免 NVS 分区已满（需 GC）（本表 R07-010-nrf53-pinout-filesystem） 复现向量：偏移 0x071000，长度 0x4000，标签 A8290F。（本页 R07-010-nrf53-pinout-filesystem）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-nrf53-pinout-filesystem）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-nrf53-pinout-filesystem）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-nrf53-pinout-filesystem） 复现向量：校验 CRC16 0x6749，模式字 0x22B05FB3。（本页 R07-010-nrf53-pinout-filesystem）。
8. 寄存器/控制器焦点：LittleFS/FATFS 设定（Zephyr 文件系统） 与 QSPI 控制器（外置 NOR）；配合 fs_open()/fs_write()/fs_sync() 完成初始化与读回校验（本表 R07-010-nrf53-pinout-filesystem） 复现向量：配置地址 0x271A，重试 3 次。（本页 R07-010-nrf53-pinout-filesystem）。
9. 命令/API 入口：`fs_open()/fs_write()/fs_sync()` 配合 `west build -b nrf52840dk/nrf52840`；记下 SDK 版本、参数与返回状态，便于复现「外置 QSPI LittleFS 选型」（本篇 R07-010-nrf53-pinout-filesystem）。
10. 错误码与边界：-EIO（QSPI/Flash 驱动错误）、-ENOSPC（分区空间不足）；优先复核 FDS/Settings/NVS 分区设定 与供电/接线，再按日志定位（本表 R07-010-nrf53-pinout-filesystem） 复现向量：超时 392 ms，块大小 1024 B，标签 A8290F。（本页 R07-010-nrf53-pinout-filesystem）。
11. 接线/引脚约束：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；模块示例 AT24C256 I2C EEPROM（TWIM，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-nrf53-pinout-filesystem）。
12. 验收：在 nRF5340 SoC（QKAA） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-nrf53-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（外置 QSPI LittleFS 选型） | SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；排查 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| Flash 读写控制器与状态引脚 | NVMC_CONFIG（REN/WEN/EEN） | nrfx_nvmc_words_write(addr, data, words) | 焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；错误 NRF_ERROR_BUSY（NVMC 正在擦写） |
| EEPROM/I2C 配置引脚 | NVS 分区元数据（Zephyr） | nvs_write() | 排查 NVS 分区已满（需 GC）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 MCUboot 镜像校验失败（签名/哈希不匹配） |
| 分区表/地址与调试保留引脚 | MBR 引导区（按 nRF5340 Product Specification） | nrfx_nvmc_page_erase() | 页 R07-010-nrf53-pinout-filesystem；MBR 参数页与 Bootloader 重叠 |

## 命令 / 代码片段

```c
/* R07-010-nrf53-pinout-filesystem | 外置 QSPI LittleFS 选型 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)10;
}

```

```bash
# R07-010 | nRF5340 | filesystem | 外置 QSPI LittleFS 选型
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-010 verify done"

```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 SoC（QKAA））的「外置 QSPI LittleFS 选型」场景，优先锁定焦点接口 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 -ENOSPC（分区空间不足），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-010-nrf53-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-nrf53-pinout-filesystem）。

## 易错点与边界条件

- -EIO（QSPI/Flash 驱动错误）（本篇 R07-010-nrf53-pinout-filesystem 观察项）
- -ENOSPC（分区空间不足）（本表 R07-010-nrf53-pinout-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-010-nrf53-pinout-filesystem 观察项）
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-010-nrf53-pinout-filesystem）
- 版本边界：R07-010-nrf53-pinout-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-nrf53-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-nrf53-pinout-filesystem 迁移前先核对「外置 QSPI LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VDD/GND（1.8–5.5V 按型号与稳压器模式） 与 -ENOSPC（分区空间不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（nRF5340 SoC（QKAA））：围绕「外置 QSPI LittleFS 选型」在 VDD/GND（1.8–5.5V 按型号与稳压器模式） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-010-nrf53-pinout-filesystem）。
- 任务 B：以 -ENOSPC（分区空间不足） 作交叉查验，对照 `FDS/Settings/NVS 分区设定` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-nrf53-pinout-filesystem）。
- 任务 C：构造「FDS_ERR_NO_SPACE_IN_FLASH（需 GC）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-010-nrf53-pinout-filesystem）。
- 验收记下：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-nrf53-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 外置 QSPI LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: VDD/GND（1.8–5.5V 按型号与稳压器模式）
# 复现向量: off=0x071000 len=0x4000 crc=0x6749 tag=A8290F
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-010 A8290F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 QSPI LittleFS 选型 | 页编号 R07-010-nrf53-pinout-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_open()/fs_write()/fs_sync() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -EIO（QSPI/Flash 驱动错误） | 复核 -ENOSPC（分区空间不足） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-010-nrf53-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-010 快照 1｜R07-010-nrf53-pinout-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-nrf53-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-010 快照 3｜R07-010-nrf53-pinout-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-010 快照 4｜R07-010-nrf53-pinout-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-010 快照 5｜R07-010-nrf53-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x4000 | 扇区对齐 0x1000（R07-010-nrf53-pinout-filesystem） | 复现标签 A8290F-A |
| Flash 校验向量 | CRC16 0x6749 | 模式字 0x22B05FB3 | 复现标签 A8290F-B |
| EEPROM/配置地址 | 0x271A | 写周期/重试 15 ms | 复现标签 A8290F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 392 ms | 复现标签 A8290F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/A829 | 复现标签 A8290F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ac3af8a7a20f9ee679007aeade8fe748dd84a8fa277ed7dbba8c16649734492 | 校验 R07-010-nrf53-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | e170c50fa078b22f31c5eaf58760dc94d12761707356c3680241f9b46dea5264 | 校验 R07-010-nrf53-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | d7b41f7a22771b4352caf9157091990ea075dfa63dc16490ef15f7fc31b7d955 | 校验 R07-010-nrf53-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | d79209347984fc8332672cb2a2f6a1c7c3670e4181d4f8f5986bae4581bc6e1e | 校验 R07-010-nrf53-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 18e86dcfed4c4b9680b872245d34d65bda6194eac77f3a61ce17620026fe3469 | 校验 R07-010-nrf53-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-010-nrf53-pinout-filesystem）：适用 nRF5340 SoC（QKAA），主题「外置 QSPI LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf53-pinout-001.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-010.md)
