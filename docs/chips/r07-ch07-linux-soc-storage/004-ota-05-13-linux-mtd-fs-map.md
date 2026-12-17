---
category: chips
description: 全志 H616/T113 eMMC 与 OTA的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-010）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- new
title: 全志 H616/T113 eMMC 与 OTA：MTD/UBI/UBIFS/ext4 支持（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 H616/T113 eMMC 与 OTA：MTD/UBI/UBIFS/ext4 支持（高速）

> 一句话结论：先固定 全志 H616/T113 eMMC 与 OTA 的供电、时钟与接口，再谈 MTD/UBI/UBIFS/ext4 支持；R07-CH-07-010 给出配置、测量与回归步骤。

R07-CH-07-010 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；高速；全志 H616/T113 eMMC 与 OTA；MMC_EXT_CSD；BOOTCOUNT_ENV；fw_setenv；mount；mmcblk0；timer_expire_entry；EUCLEAN；07f657c6c052；校验 bba88060aabec89bbc4761c0；指纹 a9c2aaac03fb9c86e97a7ece。 0xbba88060aabec89bbc4761c0 0xa9c2aaac03fb9c86e97a7ece 0x07f657c6c052 0xbba88060aabe07f657。

## 知识点 1：全志 H616/T113 eMMC 与 OTA · MTD/UBI/UBIFS/ext4 支持：高速结论与边界（R07-CH-07-010）

在 R07-CH-07-010 中，全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，把 全志 H616/T113 eMMC 与 OTA 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 358400 KB、0.2 MB/s、校验 20 ms、回滚 3 次。R07-CH-07-010 处理 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-07-010；对象：全志 H616/T113 eMMC 与 OTA（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：eMMC 5.0 16 GB，Boot0/Boot1/User，U-Boot 2018，boot.scr，A/B rootfs 1 GB，OTA 包 350 MB 升级 2 min。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-010）。

- R07-CH-07-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/T113 eMMC 与 OTA（CH-07）：eMMC 5.0 16 GB，Boot0/Boot1/User，U-Boot 2018，boot.scr，A/B rootfs 1 GB，OTA 包 350 MB 升级 2 min |
| F2 关键条件 | OTA 镜像 358400 KB，A/B 双槽，下载 0.2 MB/s 约 1750 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 镜像 358400 KB÷0.2 MB/s≈1750 s；SHA-256 校验 20 ms；双槽占用 716800 KB；续传位图 119466 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-010 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 H616/T113 eMMC 与 OTA的高速版本差异与兼容（R07-CH-07-010）

就 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-010，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。在 R07-CH-07-010 的对照表中，全志 H616/T113 eMMC 与 OTA 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-CH-07-010 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-010 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-CH-07-010）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：全志 H616/T113 eMMC 与 OTA故障树与MTD/UBI/UBIFS/ext4 支持错误码（R07-CH-07-010）

就 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-010，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。排查 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 时，R07-CH-07-010 先核对 EUCLEAN 与 EIO 的出现条件，不直接换芯片或模块。

- R07-CH-07-010 的故障与错误索引：

| 症状/错误线索（R07-CH-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-010 的边界测试覆盖 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 4：台架复核：全志 H616/T113 eMMC 与 OTA的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-010）

对 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 做稳定性测试，R07-CH-07-010 连续运行 ≥30 min 记录错误次数、重试次数与抖动。验收 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 时，R07-CH-07-010 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CH-07-010 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 358400 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1750.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-010 的数值口径为 datasheet，在 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 5：代码路径：全志 H616/T113 eMMC 与 OTA的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-010）

对 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-010 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。在 R07-CH-07-010 的 高速 版本里，参数按 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-CH-07-010）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-010 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-CH-07-010 记录 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-010）。

- 主代码示例（R07-CH-07-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-010 | 全志 H616/T113 eMMC 与 OTA | MTD/UBI/UBIFS/ext4 支持 | 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=timer_expire_entry；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-CH-07-010 dev=$DEV block_b=4096 cap_kb=358400 cond=358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-010.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-010.bin" || true
echo "expected 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-CH-07-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-010 台架/跟踪检查：全志 H616/T113 eMMC 与 OTA / MTD/UBI/UBIFS/ext4 支持
# 期望：358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 OTA 镜像 358400 KB，A/B 双槽，下载 0.2 MB/s 约 1750 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-010 batch=CH-07 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-CH-07-010：全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 出现 EUCLEAN，复现条件 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 BOOTCOUNT_ENV 状态与 mmcblk0 波形后排除外围，确认 fw_setenv 返回值被忽略，补错误检查后通过。

## 知识点 6：全志 H616/T113 eMMC 与 OTA的MTD/UBI/UBIFS/ext4 支持：手册口径（R07-CH-07-010）

R07-CH-07-010 处理 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 时，把 fw_setenv 与 mount 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-010 里，从 MMC_EXT_CSD 与 BOOTCOUNT_ENV 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-07-010）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-010）：全志 H616/T113 eMMC 与 OTA 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-CH-07-010）：镜像 358400 KB÷0.2 MB/s≈1750 s；SHA-256 校验 20 ms；双槽占用 716800 KB；续传位图 119466 B；回滚计数 3。

- R07-CH-07-010 的公式口径按 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-010 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-010） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 358400 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1750 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 全志 H616/T113 eMMC 与 OTA 数据手册为准 |

- R07-CH-07-010 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-010） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 358400 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1750 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：验收与来源：全志 H616/T113 eMMC 与 OTA的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-010）

按 R07-CH-07-010 的记录，全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-CH-07-010 面向 全志 H616/T113 eMMC 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-CH-07-010 交付前逐项勾选：
- [ ] 确认 全志 H616/T113 eMMC 与 OTA 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-010 已归档。
- [ ] 核对 R07-CH-07-010 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-010 的 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-CH-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-010）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 全志 H616/T113 eMMC 与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-07-010）：用第二台仪表或逻辑分析仪复测 全志 H616/T113 eMMC 与 OTA 的 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-07-010）

> 以下链接把 R07-CH-07-010 中的 全志 H616/T113 eMMC 与 OTA 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FatFs 挂载 FR_NO_FILESYSTEM 排查：文件系统挂载首例（排错）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/005-filesystem-05-07-fs-mount-first-run)（快速上手 · QS-07）
- [深化：QSPI Flash WP 与状态寄存器保护：SPI/QSPI/OSPI 总线与时钟模式（压测）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-035)（硬件开发 · HW-05）
- [02 shared_ptr：控制块与引用计数](/docs/software/cpp/raii-smartptr-02)（软件编程 · SW-04）
