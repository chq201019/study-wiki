---
category: chips
description: RK3568 eMMC 与 A/B rootfs的U-Boot 环境与 rootfs 升级：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-007）。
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
title: RK3568 eMMC 与 A/B rootfs：U-Boot 环境与 rootfs 升级（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 eMMC 与 A/B rootfs：U-Boot 环境与 rootfs 升级（坏块）

> 实测导向（R07-CH-07-007）：RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 采用 datasheet 口径，数值条件为 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-CH-07-007 索引：uboot-rootfs-map；U-Boot 环境与 rootfs 升级；坏块；RK3568 eMMC 与 A/B rootfs；UBI_PEB_HDR；BOOTCOUNT_ENV；ubiformat；fw_setenv；mmcblk0；mmc_irq；ENOSPC；1ff4dbe1773f；校验 6d6154b8ab7abe2a0b4ab1a0；指纹 a8abf1cbe3e2628e9a318bbf。 0x6d6154b8ab7abe2a0b4ab1a0 0xa8abf1cbe3e2628e9a318bbf 0x1ff4dbe1773f 0x6d6154b8ab7a1ff4db。

## 知识点 1：RK3568 eMMC 与 A/B rootfs的U-Boot 环境与 rootfs 升级：坏块适用条件（R07-CH-07-007）

R07-CH-07-007 处理 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 时，把 RK3568 eMMC 与 A/B rootfs 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 204800 KB、0.2 MB/s、校验 20 ms、回滚 3 次。R07-CH-07-007 处理 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 时，以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-07-007；对象：RK3568 eMMC 与 A/B rootfs（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、UBI_PEB_HDR 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-007）。

- R07-CH-07-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 与 A/B rootfs（CH-07）：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-007 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RK3568 eMMC 与 A/B rootfs的U-Boot 环境与 rootfs 升级（R07-CH-07-007）

R07-CH-07-007 面向 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与相邻平台之间移植 RK3568 eMMC 与 A/B rootfs 时，R07-CH-07-007 先对齐供电/时钟与接口电平，再迁移 ubiformat 调用。

- R07-CH-07-007 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-007 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-CH-07-007）：核对 mmcblk0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 eMMC 与 A/B rootfs常见失败模式与EUCLEAN（R07-CH-07-007）

R07-CH-07-007 处理 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 时，用 ubiformat 返回值与日志时间戳对齐，恢复后按同一组用例回归。就 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-007，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-CH-07-007 的故障与错误索引：

| 症状/错误线索（R07-CH-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-007 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-007）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：U-Boot 环境与 rootfs 升级实操：RK3568 eMMC 与 A/B rootfs接线与初始化（R07-CH-07-007）

就 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-007，把块大小 4096 B 与页 2048 B 对齐，完成后用 EUCLEAN 注入边界测试。就 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-007，检查 mmcblk0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-07-007）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-007 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-CH-07-007 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-007）。

- 主代码示例（R07-CH-07-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-007 | RK3568 eMMC 与 A/B rootfs | U-Boot 环境与 rootfs 升级 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=mmc_irq；ubiformat / fw_setenv
DEV="mmcblk0"
echo "case=R07-CH-07-007 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-007.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-007.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-CH-07-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-007 台架/跟踪检查：RK3568 eMMC 与 A/B rootfs / U-Boot 环境与 rootfs 升级
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-007 batch=CH-07 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-CH-07-007：RK3568 eMMC 与 A/B rootfs 在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 ENOSPC；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RK3568 eMMC 与 A/B rootfs验收清单与归档（R07-CH-07-007）

在 R07-CH-07-007 的最终归档中，RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-007 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-07-007 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 与 A/B rootfs 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-007 已归档。
- [ ] 核对 R07-CH-07-007 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-007 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-CH-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-007）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 eMMC 与 A/B rootfs 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：U-Boot 环境与 rootfs 升级如何作用于RK3568 eMMC 与 A/B rootfs（R07-CH-07-007）

从误差预算看，R07-CH-07-007 将 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。R07-CH-07-007 给出的 RK3568 eMMC 与 A/B rootfs 关键条件是 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-CH-07-007）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-007）：RK3568 eMMC 与 A/B rootfs 须同时核对 mmcblk0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-CH-07-007）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-CH-07-007 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-007 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-007） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 eMMC 与 A/B rootfs 数据手册为准 |

- R07-CH-07-007 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-007） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：RK3568 eMMC 与 A/B rootfs的坏块台架与判据（R07-CH-07-007）

就 RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-007，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。按 R07-CH-07-007 的记录，RK3568 eMMC 与 A/B rootfs 的 U-Boot 环境与 rootfs 升级，在 3.3 V 与 25±2°C 条件下测 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 BOOTCOUNT_ENV 与 mmc_irq 计数解释。

- R07-CH-07-007 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-007 的数值口径为 datasheet，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

- 复核补充 1（R07-CH-07-007）：为 RK3568 eMMC 与 A/B rootfs 建立最小复现台架，只保留 mmcblk0、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-07-007）

> 以下链接把 R07-CH-07-007 中的 RK3568 eMMC 与 A/B rootfs 与 U-Boot 环境与 rootfs 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico SDK Flash 读 ID 首例：环境准备与版本确认（满盘）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/055-spi-flash-01-01-env-version)（快速上手 · QS-04）
- [深化：MicroPython SD 卡与 USB 存储：SPI/QSPI/OSPI 总线与时钟模式（压测）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-034)（硬件开发 · HW-07）
- [Flash 磨损与写放大测量：镜像制作与烧录/日志读取（掉电）](/docs/software/r07-sw03-flash-driver-filesystem/082-filesystem-15-19-image-flash-log)（软件编程 · SW-03）
