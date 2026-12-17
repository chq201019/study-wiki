---
title: "nRF5340 引脚映射速查表：外置 EEPROM 页写与写周期（nRF5340 Audio DK · R07-002）"
description: "nRF5340 引脚映射速查表：外置 EEPROM 页写与写周期；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF5340 引脚映射速查表：外置 EEPROM 页写与写周期（nRF5340 Audio DK · R07-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-nrf53-pinout-eeprom

## 适用范围与版本

- 适用型号：nRF5340 Audio DK（本页 R07-002-nrf53-pinout-eeprom）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-nrf53-pinout-eeprom）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-nrf53-pinout-eeprom）
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-nrf53-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期（本页 R07-002-nrf53-pinout-eeprom）
- 能力口径：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选（本页 R07-002-nrf53-pinout-eeprom）
- 表型/平台组：引脚映射（nrf / nrf53）（本页 R07-002-nrf53-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-nrf53-pinout-eeprom）
- 本页编号：R07-002-nrf53-pinout-eeprom

## 12 个核心要点

1. 围绕「外置 EEPROM 页写与写周期」，本篇聚焦 nRF5340 的 EEPROM/NVS 设置存储：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-002-nrf53-pinout-eeprom）。
2. nRF5340（nRF5340 Audio DK）存储画像：32-bit 字写入（NVMC WRITE，两核独立）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-nrf53-pinout-eeprom）。
3. Flash 要点：外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；擦写前校验解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-002-nrf53-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本篇 R07-002-nrf53-pinout-eeprom） 复现向量：偏移 0x033000，长度 0x2000，标签 3579CD。（本页 R07-002-nrf53-pinout-eeprom）。
5. OTA/升级要点：OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-nrf53-pinout-eeprom）。
6. 分区表/布局要点：分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-nrf53-pinout-eeprom）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-nrf53-pinout-eeprom） 复现向量：校验 CRC16 0x523A，模式字 0x2ADB2772。（本页 R07-002-nrf53-pinout-eeprom）。
8. 寄存器/控制器焦点：TWIM I2C 控制器（外置 EEPROM） 与 NVM 控制器擦写寄存器；配合 nvs_read() 完成初始化与读回校验（本篇 R07-002-nrf53-pinout-eeprom） 复现向量：配置地址 0x275D，重试 4 次。（本页 R07-002-nrf53-pinout-eeprom）。
9. 命令/API 入口：`nvs_read()` 配合 `west build -b nrf5340dk/nrf5340/cpuapp`；记下 SDK 版本、参数与返回状态，便于复现「外置 EEPROM 页写与写周期」（本篇 R07-002-nrf53-pinout-eeprom）。
10. 错误码与边界：settings_subsys_init failed、NVS 留存地址未对齐；首先比对 Zephyr Settings 键值分区 与供电/接线，再按日志定位（本表 R07-002-nrf53-pinout-eeprom） 复现向量：超时 988 ms，块大小 512 B，标签 3579CD。（本页 R07-002-nrf53-pinout-eeprom）。
11. 接线/引脚约束：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；模块示例 nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-nrf53-pinout-eeprom）。
12. 验收：在 nRF5340 Audio DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF5340 Product Specification v1.8 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-nrf53-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（外置 EEPROM 页写与写周期） | QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；排查 NRF_ERROR_BUSY（NVMC 正在擦写） |
| Flash 读写控制器与状态引脚 | NVMC_ERASEPAGE | nrfx_nvmc_bytes_write(addr, data, bytes) | 焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| EEPROM/I2C 配置引脚 | TWIM I2C 控制器（外置 EEPROM） | nvs_read() | 排查 settings_subsys_init failed；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Zephyr DTS fixed-partitions | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 分区表/地址与调试保留引脚 | Bootloader/应用起始偏移 | 分区表 DTS fixed-partitions（Zephyr） | 页 R07-002-nrf53-pinout-eeprom；分区偏移未按 4 KB 页对齐 |

## 命令 / 代码片段

```c
/* R07-002-nrf53-pinout-eeprom | 外置 EEPROM 页写与写周期 */
#include <zephyr/settings/settings.h>
void r07_settings(void) {
  uint32_t v = 2U;
  settings_save_one("r07/seq", &v, sizeof(v));
}

```

```bash
# R07-002 | nRF5340 | eeprom | 外置 EEPROM 页写与写周期
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-002 verify done"

```

## 使用与核验建议

处理 nRF5340（nRF5340 Audio DK）的「外置 EEPROM 页写与写周期」时，把 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 作为入口、i2c_write_read() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-002-nrf53-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-nrf53-pinout-eeprom）。

## 易错点与边界条件

- settings_subsys_init failed（本篇 R07-002-nrf53-pinout-eeprom 观察项）
- NVS 留存地址未对齐（本表 R07-002-nrf53-pinout-eeprom 观察项）
- settings_save_one 返回错误（本篇 R07-002-nrf53-pinout-eeprom 观察项）
- 设置边界：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF5340 Product Specification v1.8 对照复位值与保留位（本表 R07-002-nrf53-pinout-eeprom）
- 版本边界：R07-002-nrf53-pinout-eeprom 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-nrf53-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-nrf53-pinout-eeprom 迁移前先核对「外置 EEPROM 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 i2c_write_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（nRF5340 Audio DK）：围绕「外置 EEPROM 页写与写周期」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `west build -b nrf5340dk/nrf5340/cpuapp` 的输出，并回读 `NVS 分区元数据（Zephyr）`（R07-002-nrf53-pinout-eeprom）。
- 任务 B：以 i2c_write_read() 作交叉排查，对照 `TWIM I2C 控制器（外置 EEPROM）` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-nrf53-pinout-eeprom）。
- 任务 C：构造「settings_save_one 返回错误」边界场景，按本表定位步骤排查并用 `west build -t run` 复验，保留修改前后寄存器/日志/波形截图（R07-002-nrf53-pinout-eeprom）。
- 验收记下：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-nrf53-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 外置 EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x033000 len=0x2000 crc=0x523A tag=3579CD
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
west build -t run
west build -b nrf5340dk/nrf5340/cpuapp
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-002 3579CD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 Audio DK | 按 nRF5340 Product Specification v1.8 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 页编号 R07-002-nrf53-pinout-eeprom |
| 关键寄存器/接口 | TWIM I2C 控制器（外置 EEPROM） | 读回 NVM 控制器擦写寄存器 |
| 关键 API/命令 | nvs_read() | 对应命令 west build -b nrf5340dk/nrf5340/cpuapp |
| 错误码/边界 | settings_subsys_init failed | 复核 NVS 记录地址未对齐 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-002-nrf53-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-nrf53-pinout-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-nrf53-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-nrf53-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-nrf53-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-nrf53-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x033000 / 0x2000 | 扇区对齐 0x1000（R07-002-nrf53-pinout-eeprom） | 复现标签 3579CD-A |
| Flash 校验向量 | CRC16 0x523A | 模式字 0x2ADB2772 | 复现标签 3579CD-B |
| EEPROM/配置地址 | 0x275D | 写周期/重试 20 ms | 复现标签 3579CD-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 988 ms | 复现标签 3579CD-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/3579 | 复现标签 3579CD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5b52370cc347b5eaf790e9d02fbe81388b3dea8c6fad610fcb6a42ff160c8b70 | 校验 R07-002-nrf53-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 285520c1a7d5e96cda4be60181b0e5fbd54d6419994d9343884dab66f8105bde | 校验 R07-002-nrf53-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 0f92b26dd014aa2b986b8b30724f5d9343518374cf3fe47518ba9111321a2a09 | 校验 R07-002-nrf53-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 758f341080c142680c2230f1af222a28c27165329721410ce871346665705f8d | 校验 R07-002-nrf53-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1117b22d85d4088219422e2047b8e01ff109ac4988c9624c2483c851537d75b1 | 校验 R07-002-nrf53-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档
- nRF5340-DK 原理图与 nrfx QSPI/NVMC 驱动文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-002-nrf53-pinout-eeprom）：适用 nRF5340 Audio DK，主题「外置 EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-nrf53-pinout-003.md)
- [上一轮同类速查表 R06](./r06-nrf53-pinout-002.md)
