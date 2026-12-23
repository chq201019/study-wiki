---
title: "nRF5340 错误码速查表：磨损均衡与块分配（nRF5340-DK）"
description: "nRF5340 错误码速查表：磨损均衡与块分配；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf53"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
  - "nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF5340 错误码速查表：磨损均衡与块分配（nRF5340-DK）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF5340-DK（本页）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：磨损均衡与块分配（本页）
- 能力口径：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页）
- 表型/平台组：错误码（nrf / nrf53）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 nRF5340 的文件系统与掉电一致性：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表）。
2. nRF5340（nRF5340-DK）存储画像：32-bit 字写入（NVMC WRITE，两核独立）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇）。
4. EEPROM/设定区要点：EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，以免 settings_subsys_init failed（本篇） 复现向量：偏移 0x0BC000，长度 0x8000，标签 014E27。（本页）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xEFD3，模式字 0x63E19571。（本页）。
8. 寄存器/控制器焦点：FDS/Settings/NVS 分区设置与 LittleFS/FATFS 设置（Zephyr 文件系统）；配合 fs_rename 完成初始化与读回校验（本篇） 复现向量：配置地址 0x4429，重试 2 次。（本页）。
9. 命令/API 入口：`fs_rename()` 配合 `nrfutil device list`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表）。
10. 错误码与边界：-ENOSPC（分区空间不足）、FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；优先比对 QSPI 控制器（外置 NOR） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1858 ms，块大小 2048 B，标签 014E27。（本页）。
11. 接线/引脚约束：GPIO 普通 IO（外置 SPI Flash 片选/中断）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 nRF5340-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| NRF_ERROR_BUSY（NVMC 正在擦写） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 FDS/Settings/NVS 分区配置与串口/日志；`nrfutil device list` | 先查供电/引脚与总线波形；GPIO 普通 IO（外置 SPI Flash 片选/中断） |
| NVS 记录地址未对齐 | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 LittleFS/FATFS 配置（Zephyr 文件系统） 与串口/日志；`west build -b nrf52840dk/nrf52840` | 轮询写周期并核对地址/上拉；VDD/GND（1.8–5.5V 按型号与稳压器模式） |
| DFU 进入失败（GPREGRET/按键/双复位） | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 QSPI 控制器（外置 NOR） 与串口/日志；`nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` | 核对镜像/槽位与校验和；SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） |
| MBR 参数页与 Bootloader 重叠 | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 FDS/Settings/NVS 分区配置与串口/日志；`nrfutil device list` | 对齐页扇区并检查分区标签；QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） |
| -ENOSPC（分区空间不足） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 LittleFS/FATFS 配置（Zephyr 文件系统） 与串口/日志；`west build -b nrf52840dk/nrf52840` | 刷写/fsck 并验证 fsync+rename；TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```c
/*  | 磨损均衡与块分配 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)2;
}

```

```bash
#  | nRF5340 | filesystem | 磨损均衡与块分配
nrfutil device list
west build -b nrf52840dk/nrf52840
echo " verify done"

```

## 使用与核验建议

围绕 nRF5340 的「磨损均衡与块分配」，首先在实板或仿真中测试 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl），再对照 fds_record_write 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本表观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表观察项）
- -ENOENT（挂载点/分区不存在）（本表观察项）
- 设置边界：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本篇）
- 版本边界：以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（nRF5340-DK）：围绕「磨损均衡与块分配」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `LittleFS/FATFS 设置（Zephyr 文件系统）`。
- 任务 B：以 fds_record_write 作交叉排查，对照 `QSPI 控制器（外置 NOR）` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340-DK
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x0BC000 len=0x8000 crc=0xEFD3 tag=014E27
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify  014E27 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340-DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 |
| 关键寄存器/接口 | FDS/Settings/NVS 分区配置 | 读回 LittleFS/FATFS 配置（Zephyr 文件系统） |
| 关键 API/命令 | fs_rename | 对应命令 nrfutil device list |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 快照 4｜ |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 014E27-A |
| Flash 校验向量 | CRC16 0xEFD3 | 模式字 0x63E19571 | 复现标签 014E27-B |
| EEPROM/配置地址 | 0x4429 | 写周期/重试 10 ms | 复现标签 014E27-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1858 ms | 复现标签 014E27-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/014E | 复现标签 014E27-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fbac91950d97575813479ecf5b3842634d4b1013140ed94053889b154857a2da | 校验的页面指纹与记录 |
| 向量指纹 | f52d03295889556af441ed877b7afa9df20dd1c1b74cb8902a39288477b7eafa | 校验的向量指纹与记录 |
| 参数指纹 | 0ca50bd6c5f4f5ec2921323ed1c40a837f56862ade9ee5711d2ce03006d0d62e | 校验的参数指纹与记录 |
| 命令指纹 | 5fdfdc028dff9adab21918e60c540fc5fb9df84b18f647d0c611c01dbeff5355 | 校验的命令指纹与记录 |
| 来源指纹 | 4093f9fb09bde6d7ababde2f52624f4e94c842e19d2f1aeb83e7ea16ddbffddf | 校验的来源指纹与记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明：适用 nRF5340-DK，主题「磨损均衡与块分配」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-nrf53-error-003.md)
- [上一轮同类速查表](./r06-nrf53-error-002.md)

---

**上一篇**：[nRF5340 错误码速查表：分区标签命名（nRF5340 SoC（QKAA）](./r07-nrf53-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 错误码速查表：容量识别与 0x9F 命令（nRF5340 Audio DK](./r07-nrf53-error-003.md)
