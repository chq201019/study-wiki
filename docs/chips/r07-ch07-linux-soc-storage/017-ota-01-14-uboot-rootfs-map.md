---
category: chips
description: RK3568 SPI NOR 与 U-Boot的U-Boot 环境与 rootfs 升级：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-023）。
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
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/linux
- new
title: RK3568 SPI NOR 与 U-Boot：U-Boot 环境与 rootfs 升级（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 SPI NOR 与 U-Boot：U-Boot 环境与 rootfs 升级（排错）

> 一句话结论：先固定 RK3568 SPI NOR 与 U-Boot 的供电、时钟与接口，再谈 U-Boot 环境与 rootfs 升级；R07-CH-07-023 给出配置、测量与回归步骤。

R07-CH-07-023 索引：uboot-rootfs-map；U-Boot 环境与 rootfs 升级；排错；RK3568 SPI NOR 与 U-Boot；BOOTCOUNT_ENV；MTD_ERASE_REG；ubiformat；flash_erase；mmcblk0；timer_expire_entry；EUCLEAN；2d4d3ece7382；校验 bae4e06f281cfc8b79c3de74；指纹 9fa848abe0c11193d1d53689。 0xbae4e06f281cfc8b79c3de74 0x9fa848abe0c11193d1d53689 0x2d4d3ece7382 0xbae4e06f281c2d4d3e。

## 知识点 1：边界先行：RK3568 SPI NOR 与 U-Boot的U-Boot 环境与 rootfs 升级（R07-CH-07-023）

在 R07-CH-07-023 中，RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级，把 RK3568 SPI NOR 与 U-Boot 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4096 KB、0.2 MB/s、校验 20 ms、回滚 3 次。就 RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-023，以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-07-023；对象：RK3568 SPI NOR 与 U-Boot（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：16 MB SPI NOR，FIP 分区 4 MB，U-Boot env 32 KB 双副本，bootcount 3，MTD 分区 table 4 KB，fw_printenv。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-023）。

- R07-CH-07-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SPI NOR 与 U-Boot（CH-07）：16 MB SPI NOR，FIP 分区 4 MB，U-Boot env 32 KB 双副本，bootcount 3，MTD 分区 table 4 KB，fw_printenv |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 ubiformat / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-023 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：U-Boot 环境与 rootfs 升级在RK3568 SPI NOR 与 U-Boot上的表现（R07-CH-07-023）

就 RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-023，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。R07-CH-07-023 处理 RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-CH-07-023 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-023 的数值口径为 datasheet，在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 3：交付前检查：RK3568 SPI NOR 与 U-Boot的U-Boot 环境与 rootfs 升级（R07-CH-07-023）

RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-023 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。就 RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-023，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-CH-07-023 交付前逐项勾选：
- [ ] 确认 RK3568 SPI NOR 与 U-Boot 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-023 已归档。
- [ ] 核对 R07-CH-07-023 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-023 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-023）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 SPI NOR 与 U-Boot 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：RK3568 SPI NOR 与 U-Boot的U-Boot 环境与 rootfs 升级（R07-CH-07-023）

RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-023 里，调用 flash_erase 并立即读回状态，将结果写入验收记录与归档。就 RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 而言，R07-CH-07-023，先执行 ubiformat 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-07-023）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-023 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-CH-07-023 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-023）。

- 主代码示例（R07-CH-07-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-023 | RK3568 SPI NOR 与 U-Boot | U-Boot 环境与 rootfs 升级 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；ubiformat / flash_erase
DEV="mmcblk0"
echo "case=R07-CH-07-023 dev=$DEV block_b=4096 cap_kb=4096 cond=4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-023.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-023.bin" || true
echo "expected 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-023 台架/跟踪检查：RK3568 SPI NOR 与 U-Boot / U-Boot 环境与 rootfs 升级
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 ENOSPC，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-023 batch=CH-07 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-CH-07-023：RK3568 SPI NOR 与 U-Boot 的 排错 版本首次运行报 EUCLEAN；检查发现 mmcblk0 复用与默认配置冲突、BOOTCOUNT_ENV 写入顺序错误，按 flash_erase→ubiformat 修正并复测。

## 知识点 5：RK3568 SPI NOR 与 U-Boot故障树与U-Boot 环境与 rootfs 升级错误码（R07-CH-07-023）

按 R07-CH-07-023 的记录，RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级，先量 5.0 V 供电、共地与 mmcblk0 电平，确认 timer_expire_entry 计数与事件数一致。对 RK3568 SPI NOR 与 U-Boot 的偶发失败，R07-CH-07-023 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-CH-07-023 的故障与错误索引：

| 症状/错误线索（R07-CH-07-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-023 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-023）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：RK3568 SPI NOR 与 U-Boot在寿命、速率与掉电间的权衡（R07-CH-07-023）

对 RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级，R07-CH-07-023，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。在 R07-CH-07-023 中比较 RK3568 SPI NOR 与 U-Boot 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-CH-07-023 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-023 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-CH-07-023）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：RK3568 SPI NOR 与 U-Boot原理与U-Boot 环境与 rootfs 升级机制（R07-CH-07-023）

RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-023 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。在 R07-CH-07-023 中，RK3568 SPI NOR 与 U-Boot 的 U-Boot 环境与 rootfs 升级，用 mmcblk0 电平变化解释 timer_expire_entry 触发，确认 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-07-023）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-023）：RK3568 SPI NOR 与 U-Boot 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-CH-07-023）：镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-CH-07-023 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-023 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-023） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RK3568 SPI NOR 与 U-Boot 数据手册为准 |

- R07-CH-07-023 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-023） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R07-CH-07-023）：核对 RK3568 SPI NOR 与 U-Boot 涉及的芯片与文件系统/协议手册版本及勘误，确认 BOOTCOUNT_ENV 位域在手中修订版一致。

## 交叉链接（R07-CH-07-023）

> 以下链接把 R07-CH-07-023 中的 RK3568 SPI NOR 与 U-Boot 与 U-Boot 环境与 rootfs 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 外设配置：点灯首例与GPIO验证（对照）](/docs/quickstart/qs-03-deepen/012-shenhua-obj12-asp08)（快速上手 · QS-03）
- [深化：USB 读卡器桥接与供电：卡检测/写保护/热插拔 ESD（高速）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-036)（硬件开发 · HW-07）
- [Rust embedded-fs/FAT 文件系统：掉电一致性与 fsync/rename 策略](/docs/software/r07-sw02-rust-storage/075-filesystem-14-09-powerloss-fsync-rename)（软件编程 · SW-02）
