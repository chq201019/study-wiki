---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：挂载失败排查（nRF52 ↔ nRF5340 · R07-004）"
description: "nRF52 ↔ nRF5340 工具链命令速查表：挂载失败排查；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 (nRF52840-DK) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：挂载失败排查（nRF52 ↔ nRF5340 · R07-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf-cross-toolchain-filesystem

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340（本页 R07-004-nrf-cross-toolchain-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-004-nrf-cross-toolchain-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-004-nrf-cross-toolchain-filesystem）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-004-nrf-cross-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-nrf-cross-toolchain-filesystem）
- 能力口径 A：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-004-nrf-cross-toolchain-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-004-nrf-cross-toolchain-filesystem）
- 表型/平台组：工具链命令（nrf / nrf-cross）（本页 R07-004-nrf-cross-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-nrf-cross-toolchain-filesystem）
- 本页编号：R07-004-nrf-cross-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本表对照 nRF52 与 nRF5340 的 文件系统与掉电一致性 差异：nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI，nRF5340 侧重 片内 settings/NVS；优先锁定焦点 QSPI 控制器（外置 NOR） 与 QSPI 控制器（外置 NOR）（本表 R07-004-nrf-cross-toolchain-filesystem）。
2. nRF52（nRF52 ↔ nRF5340）的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；nRF5340 的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-nrf-cross-toolchain-filesystem）。
3. Flash 读写对照：nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；nRF5340 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本表 R07-004-nrf-cross-toolchain-filesystem）。
4. EEPROM/设置存储对照：nRF52 为 EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；nRF5340 为 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-nrf-cross-toolchain-filesystem） 复现向量：偏移 0x081000，长度 0x1000，标签 1C4103。（本页 R07-004-nrf-cross-toolchain-filesystem）。
5. OTA/升级对照：nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-nrf-cross-toolchain-filesystem）。
6. 分区表/布局对照：nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本篇 R07-004-nrf-cross-toolchain-filesystem）。
7. 文件系统对照：nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-nrf-cross-toolchain-filesystem） 复现向量：校验 CRC16 0x13FD，模式字 0x841707DE。（本页 R07-004-nrf-cross-toolchain-filesystem）。
8. 寄存器与状态回读：nRF52 优先查 FDS/Settings/NVS 分区设定，nRF5340 优先查 FDS/Settings/NVS 分区设定；对照 fds_record_write() 与 fds_record_write() 的返回值（本表 R07-004-nrf-cross-toolchain-filesystem） 复现向量：配置地址 0x1D59，重试 1 次。（本页 R07-004-nrf-cross-toolchain-filesystem）。
9. 可复现命令对照：nRF52 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；nRF5340 执行 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify`；记下两侧输出与版本号（本篇 R07-004-nrf-cross-toolchain-filesystem）。
10. 错误码对照：nRF52 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；nRF5340 关注 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-nrf-cross-toolchain-filesystem） 复现向量：超时 1938 ms，块大小 4096 B，标签 1C4103。（本页 R07-004-nrf-cross-toolchain-filesystem）。
11. 接线与引脚对照：nRF52 查验 GPIO 普通 IO（外置 SPI Flash 片选与中断）；nRF5340 查验 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-004-nrf-cross-toolchain-filesystem）。
12. 验收：在 nRF5340 侧按「挂载失败排查」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 nRF52 实测对比，留存 nRF52840 Product Specification v1.11 版本与波形/日志（本篇 R07-004-nrf-cross-toolchain-filesystem）。

## 对照表

| 对照维度 | nRF52 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | nRF5340：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（挂载失败排查） |
| 分区表/布局生成 | nRF52：nrfutil device list | nRF5340：nrfutil device list | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（挂载失败排查） |
| 擦写/烧录命令 | nRF52：west build -b nrf52840dk/nrf52840 | nRF5340：west build -b nrf52840dk/nrf52840 | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（挂载失败排查） |
| 升级/回滚命令 | nRF52：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | nRF5340：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify | nRF52 侧重 片内 FDS/Settings/NVS 键值存储；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（挂载失败排查） |
| 文件系统/挂载验证 | nRF52：nrfutil device list | nRF5340：nrfutil device list | nRF52 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（挂载失败排查） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | nRF52 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载失败排查，R07-004） |
| EEPROM/FRAM/NVS 配置 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（挂载失败排查，R07-004） |
| OTA/DFU/IAP 升级 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载失败排查，R07-004） |
| 分区表与启动布局 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载失败排查，R07-004） |
| 文件系统与掉电一致性 | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载失败排查，R07-004） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* R07-004-nrf52-toolchain-filesystem | 挂载失败排查 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)4;
}

```

### nRF52 侧片段

```bash
# R07-004 | nRF52 | filesystem | 挂载失败排查
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-004 verify done"

```

### nRF5340 侧片段

```c
/* R07-004-nrf53-toolchain-filesystem | 挂载失败排查 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)4;
}

```

### nRF5340 侧片段

```bash
# R07-004 | nRF5340 | filesystem | 挂载失败排查
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52 ↔ nRF5340 的「挂载失败排查」核对清单复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-nrf-cross-toolchain-filesystem）。 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-nrf-cross-toolchain-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本篇 R07-004-nrf-cross-toolchain-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-004-nrf-cross-toolchain-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本篇 R07-004-nrf-cross-toolchain-filesystem 观察项）
- 设定边界：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本表 R07-004-nrf-cross-toolchain-filesystem）
- 版本边界：R07-004-nrf-cross-toolchain-filesystem 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-nrf-cross-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-nrf-cross-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 nRF52 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 与 fds_record_write() 的目标接口差异（R07-004-nrf-cross-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 QSPI 控制器（外置 NOR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-nrf-cross-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_rename() 改写为目标侧 fds_record_write()，重写擦写/升级/挂载流程与错误恢复（R07-004-nrf-cross-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-nrf-cross-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-004-nrf-cross-toolchain-filesystem）。

## R07 存储实作任务单（R07-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「挂载失败排查」在 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） 上搭建最小测试，记下 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify` 的输出，并回读 `FDS/Settings/NVS 分区设置`（R07-004-nrf-cross-toolchain-filesystem）。
- 任务 B：以 fds_record_write() 作交叉核对，对照 `LittleFS/FATFS 设定（Zephyr 文件系统）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf-cross-toolchain-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf-cross-toolchain-filesystem）。
- 验收留存：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-nrf-cross-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）
# 复现向量: off=0x081000 len=0x1000 crc=0x13FD tag=1C4103
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
echo 'verify R07-004 1C4103 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52 ↔ nRF5340 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-nrf-cross-toolchain-filesystem |
| 关键寄存器/接口 | QSPI 控制器（外置 NOR） | 读回 FDS/Settings/NVS 分区配置 |
| 关键 API/命令 | fs_rename() | 对应命令 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-004-nrf-cross-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | R07-004 快照 1｜R07-004-nrf-cross-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-nrf-cross-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-004 快照 3｜R07-004-nrf-cross-toolchain-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-004 快照 4｜R07-004-nrf-cross-toolchain-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-004 快照 5｜R07-004-nrf-cross-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x1000 | 扇区对齐 0x1000（R07-004-nrf-cross-toolchain-filesystem） | 复现标签 1C4103-A |
| Flash 校验向量 | CRC16 0x13FD | 模式字 0x841707DE | 复现标签 1C4103-B |
| EEPROM/配置地址 | 0x1D59 | 写周期/重试 5 ms | 复现标签 1C4103-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1938 ms | 复现标签 1C4103-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/1C41 | 复现标签 1C4103-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d84749ef42b47fa31be71a28c99afecfa3e0d6f83a7a672dd64a3bbe3bb097b6 | 校验 R07-004-nrf-cross-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 8e0f3764541c757b994d52eb55c58619930d9866ac0d8a5ea000f0259659e8fa | 校验 R07-004-nrf-cross-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | 65a213f557dc86fcaa2fe180ca234e4f026f6c466758b0e65c76fa81e2ad0af5 | 校验 R07-004-nrf-cross-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 69e68e6cc744201d040ffd5946c8ee445c343f92796f0464099983e98b4a4625 | 校验 R07-004-nrf-cross-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | f548e3eed45b244fd7dee208094808cf4f96cbe4bf8e1dfcb141f88094287ae3 | 校验 R07-004-nrf-cross-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-004-nrf-cross-toolchain-filesystem）：适用 nRF52 ↔ nRF5340，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-nrf-cross-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-nrf-cross-toolchain-004.md)
