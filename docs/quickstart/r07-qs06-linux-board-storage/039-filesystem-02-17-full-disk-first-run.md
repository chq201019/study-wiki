---
category: quickstart
description: Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-050）。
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
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- platform/linux
- new
title: Linux 挂载 ext4/FAT32/vfat 首例：空间不足/满盘首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 挂载 ext4/FAT32/vfat 首例：空间不足/满盘首例（满盘）

> 先看结论：Linux 挂载 ext4/FAT32/vfat 首例 做 空间不足/满盘首例 时，先量 /dev/mtd0 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，再读 UBI_PEB_HDR/BOOTCOUNT_ENV 确认配置已生效（R07-QS-06-050）。

R07-QS-06-050 索引：full-disk-first-run；空间不足/满盘首例；满盘；Linux 挂载 ext4/FAT32/vfat 首例；UBI_PEB_HDR；BOOTCOUNT_ENV；fw_setenv；mount；/dev/mtd0；timer_expire_entry；EIO；3db634544bda；校验 0371ac8eeb1ffac361f31712；指纹 c4e2e4029627ffc9f42a0225。 0x0371ac8eeb1ffac361f31712 0xc4e2e4029627ffc9f42a0225 0x3db634544bda 0x0371ac8eeb1f3db634。

## 知识点 1：空间不足/满盘首例落点：Linux 挂载 ext4/FAT32/vfat 首例判定口径（R07-QS-06-050）

就 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 而言，R07-QS-06-050，以 3.3 V 供电与 BOOTCOUNT_ENV 状态为起判条件，未满足边界时不得进入下一阶段。就 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 而言，R07-QS-06-050，以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-06-050；对象：Linux 挂载 ext4/FAT32/vfat 首例（QS-06 / 文件系统与掉电一致性）。
- 关键约束：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-QS-06-050）。

- R07-QS-06-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 挂载 ext4/FAT32/vfat 首例（QS-06）：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck |
| F2 关键条件 | 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-050 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从UBI_PEB_HDR看Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例（R07-QS-06-050）

对 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，R07-QS-06-050 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。对 Linux 挂载 ext4/FAT32/vfat 首例，R07-QS-06-050 提醒容量与页大小是两回事：fw_setenv 的参数须与 /dev/mtd0 电平及 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 匹配。

- 平台事实（R07-QS-06-050）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-050）：Linux 挂载 ext4/FAT32/vfat 首例 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-QS-06-050）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-QS-06-050 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-050 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-050） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 挂载 ext4/FAT32/vfat 首例 数据手册为准 |

- R07-QS-06-050 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-050） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：一步一验：Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例（R07-QS-06-050）

对 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，R07-QS-06-050，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。对 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，R07-QS-06-050，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-06-050）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-050 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-QS-06-050 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-050）。

- 主代码示例（R07-QS-06-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-050 | Linux 挂载 ext4/FAT32/vfat 首例 | 空间不足/满盘首例 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-QS-06-050 dev=$DEV block_b=512 cap_kb=128 cond=块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-050.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-050.bin" || true
echo "expected 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-050 台架/跟踪检查：Linux 挂载 ext4/FAT32/vfat 首例 / 空间不足/满盘首例
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 EUCLEAN，再记录 块 512 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-06-050 batch=QS-06 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-06-050：满盘 验证中 Linux 挂载 ext4/FAT32/vfat 首例 触发“EIO”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 UBI_PEB_HDR 发现配置位未生效，修正后恢复 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 4：移植视角：空间不足/满盘首例的另一种实现（R07-QS-06-050）

版本对照提醒（R07-QS-06-050）：Linux 挂载 ext4/FAT32/vfat 首例 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-QS-06-050 中，Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，用同一组 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。

- R07-QS-06-050 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-050 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-QS-06-050）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例（R07-QS-06-050）

就 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 而言，R07-QS-06-050，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。对 Linux 挂载 ext4/FAT32/vfat 首例 的读写测试，R07-QS-06-050 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-QS-06-050 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-06-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-06-050 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 6：从timer_expire_entry查Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例异常（R07-QS-06-050）

按 R07-QS-06-050 的记录，Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，注入 EUCLEAN 检查保护与恢复动作，恢复后按同一组用例回归。在 R07-QS-06-050 中，Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，对比正常与失败现场的 UBI_PEB_HDR 读回，修复后追加一条回归测试。

- R07-QS-06-050 的故障与错误索引：

| 症状/错误线索（R07-QS-06-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-050 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-050）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 7：Linux 挂载 ext4/FAT32/vfat 首例的满盘证据链与复盘（R07-QS-06-050）

R07-QS-06-050 面向 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 在 R07-QS-06-050 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-QS-06-050 交付前逐项勾选：
- [ ] 确认 Linux 挂载 ext4/FAT32/vfat 首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-050 已归档。
- [ ] 核对 R07-QS-06-050 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-050 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-050）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 挂载 ext4/FAT32/vfat 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-06-050）

> 以下链接把 R07-QS-06-050 中的 Linux 挂载 ext4/FAT32/vfat 首例 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 RRAM 与存储：内部 Flash 映射与页/扇区（满盘）](/docs/chips/r07-ch04-nrf-storage/020-eeprom-08-01-internal-flash-map)（芯片专栏 · CH-04）
- [STM32 掉电检测 PVD 中断：存储接口引脚与供电（对照）](/docs/hardware/r07-hw05-powerloss-hardware/026-filesystem-01-01-storage-pin-power)（硬件开发 · HW-05）
- [深化：Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取（排错）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-018)（软件编程 · SW-02）
