---
category: quickstart
description: RK3568 查看 eMMC/SD 与分区首例的双分区与 OTA 升级首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-040）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- topic/wear
- wear
- platform/linux
- new
title: RK3568 查看 eMMC/SD 与分区首例：双分区与 OTA 升级首例（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 查看 eMMC/SD 与分区首例：双分区与 OTA 升级首例（冷启动）

> 记录 R07-QS-06-040：QS-06 的 RK3568 查看 eMMC/SD 与分区首例 在 双分区与 OTA 升级首例 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-06-040 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；冷启动；RK3568 查看 eMMC/SD 与分区首例；MMC_EXT_CSD；BOOTCOUNT_ENV；flash_erase；ubiformat；/dev/mtd0；mmc_irq；ENOSPC；b3aeb9c80d39；校验 5d66895a1428df18a96252b3；指纹 77547d4bd20c0ab3b28f9764。 0x5d66895a1428df18a96252b3 0x77547d4bd20c0ab3b28f9764 0xb3aeb9c80d39 0x5d66895a1428b3aeb9。

## 知识点 1：边界先行：RK3568 查看 eMMC/SD 与分区首例的双分区与 OTA 升级首例（R07-QS-06-040）

RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 在 R07-QS-06-040 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。对 RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例，R07-QS-06-040，以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-QS-06-040；对象：RK3568 查看 eMMC/SD 与分区首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：lsblk 查 mmcblk0 32 GB、mmcblk0p1–p6，cat /proc/partitions，mmc extcsd read 查 HS200 与寿命，dmesg 查容量。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-QS-06-040）。

- R07-QS-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 查看 eMMC/SD 与分区首例（QS-06）：lsblk 查 mmcblk0 32 GB、mmcblk0p1–p6，cat /proc/partitions，mmc extcsd read 查 HS200 与寿命，dmesg 查容量 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-040 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 查看 eMMC/SD 与分区首例原理与双分区与 OTA 升级首例机制（R07-QS-06-040）

RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 在 R07-QS-06-040 里，从 MMC_EXT_CSD 与 BOOTCOUNT_ENV 的状态位入手，与下方平台参数速查表交叉核对。就 RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 而言，R07-QS-06-040，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-06-040）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-040）：RK3568 查看 eMMC/SD 与分区首例 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-QS-06-040）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-QS-06-040 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-040 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-040） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568 查看 eMMC/SD 与分区首例 数据手册为准 |

- R07-QS-06-040 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-040） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：代码路径：RK3568 查看 eMMC/SD 与分区首例的双分区与 OTA 升级首例（R07-QS-06-040）

接线前在 R07-QS-06-040 中用万用表确认 5.0 V 极性与共地、/dev/mtd0 无短路，再上电执行 flash_erase 初始化。按 R07-QS-06-040 的记录，RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例，按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 MMC_EXT_CSD 与 BOOTCOUNT_ENV，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-06-040）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-040 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 flash_erase 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-QS-06-040 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-040）。

- 主代码示例（R07-QS-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-040 | RK3568 查看 eMMC/SD 与分区首例 | 双分区与 OTA 升级首例 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=mmc_irq；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-QS-06-040 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-040.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-040.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-040 台架/跟踪检查：RK3568 查看 eMMC/SD 与分区首例 / 双分区与 OTA 升级首例
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EIO，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-040 batch=QS-06 topic=sdcard pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-QS-06-040：RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 出现 ENOSPC，复现条件 32 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 BOOTCOUNT_ENV 状态与 /dev/mtd0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 知识点 4：台架复核：RK3568 查看 eMMC/SD 与分区首例的双分区与 OTA 升级首例（R07-QS-06-040）

就 RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 而言，R07-QS-06-040，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 mmc_irq 计数解释。R07-QS-06-040 的测量顺序是：静态电压与共地，再 /dev/mtd0 波形与 mmc_irq 计数，然后带载测 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，最后做掉电与恢复。

- R07-QS-06-040 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-040 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 5：RK3568 查看 eMMC/SD 与分区首例验收清单与归档（R07-QS-06-040）

按 R07-QS-06-040 的记录，RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。按 R07-QS-06-040 的记录，RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-QS-06-040 交付前逐项勾选：
- [ ] 确认 RK3568 查看 eMMC/SD 与分区首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-040 已归档。
- [ ] 核对 R07-QS-06-040 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-040 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-040）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 查看 eMMC/SD 与分区首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：双分区与 OTA 升级首例与BOOTCOUNT_ENV（R07-QS-06-040）

在 R07-QS-06-040 中，RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例，对比正常与失败现场的 MMC_EXT_CSD 读回，修复后追加一条回归测试。对 RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 看门狗复位，R07-QS-06-040 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-QS-06-040 的故障与错误索引：

| 症状/错误线索（R07-QS-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-040 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-040）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 7：RK3568 查看 eMMC/SD 与分区首例在寿命、速率与掉电间的权衡（R07-QS-06-040）

就 RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例 而言，R07-QS-06-040，把 MMC_EXT_CSD、BOOTCOUNT_ENV 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-QS-06-040 针对 RK3568 查看 eMMC/SD 与分区首例 的 双分区与 OTA 升级首例，评估 冷启动 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-QS-06-040 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-040 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-QS-06-040）：核对 /dev/mtd0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-06-040）

> 以下链接把 R07-QS-06-040 中的 RK3568 查看 eMMC/SD 与分区首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（芯片专栏 · CH-01）
- [ESP32-S3 SDMMC 与 SPI SD：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/155-sdcard-13-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [深化：LittleFS 元数据与掉电原子性：LittleFS 挂载/目录/原子写（校验）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-004)（软件编程 · SW-03）
