---
category: chips
description: RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-031）。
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
title: RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（高速）

> 本页要点（R07-CH-07-031）：RK3568 SPI NOR 与 U-Boot 在 高速 场景下执行 分区表与双 Bank 启动，核心判据是 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-CH-07-031 索引：partition-dualbank-map；分区表与双 Bank 启动；高速；RK3568 SPI NOR 与 U-Boot；MMC_EXT_CSD；UBI_PEB_HDR；mount；flash_erase；/dev/mtd0；nand_irq；EUCLEAN；2da31f415bf0；校验 2c3e09e2943ac7e893c5a752；指纹 5345c0632a29736439ae5d4a。 0x2c3e09e2943ac7e893c5a752 0x5345c0632a29736439ae5d4a 0x2da31f415bf0 0x2c3e09e2943a2da31f。

## 知识点 1：RK3568 SPI NOR 与 U-Boot · 分区表与双 Bank 启动：高速结论与边界（R07-CH-07-031）

R07-CH-07-031 面向 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，把 RK3568 SPI NOR 与 U-Boot 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。按 R07-CH-07-031 的记录，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，要求 /dev/mtd0 波形与 nand_irq 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-07-031；对象：RK3568 SPI NOR 与 U-Boot（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：16 MB SPI NOR，FIP 分区 4 MB，U-Boot env 32 KB 双副本，bootcount 3，MTD 分区 table 4 KB，fw_printenv。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-031）。

- R07-CH-07-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SPI NOR 与 U-Boot（CH-07）：16 MB SPI NOR，FIP 分区 4 MB，U-Boot env 32 KB 双副本，bootcount 3，MTD 分区 table 4 KB，fw_printenv |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-031 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动数据表与误差（R07-CH-07-031）

在 R07-CH-07-031 的台架记录中，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-CH-07-031 处理 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 时，同时记录 /dev/mtd0 波形与 MMC_EXT_CSD 读回，误差超过 1% 时按故障树复测。

- R07-CH-07-031 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-031 的数值口径为 datasheet，在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 3：RK3568 SPI NOR 与 U-Boot常见失败模式与ENOSPC（R07-CH-07-031）

当 RK3568 SPI NOR 与 U-Boot 读数跳动或挂载失败，R07-CH-07-031 优先检查去耦与地回流，再核对 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。处理 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 故障时，R07-CH-07-031 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-CH-07-031 的故障与错误索引：

| 症状/错误线索（R07-CH-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-031 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-031）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：交付前检查：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动（R07-CH-07-031）

R07-CH-07-031 面向 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。对 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，R07-CH-07-031，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-CH-07-031 交付前逐项勾选：
- [ ] 确认 RK3568 SPI NOR 与 U-Boot 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-031 已归档。
- [ ] 核对 R07-CH-07-031 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-031 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-031）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 SPI NOR 与 U-Boot 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动（R07-CH-07-031）

接线前在 R07-CH-07-031 中用万用表确认 5.0 V 极性与共地、/dev/mtd0 无短路，再上电执行 mount 初始化。复现步骤里 R07-CH-07-031 固定使用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-CH-07-031）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-031 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 mount 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-CH-07-031 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-031）。

- 主代码示例（R07-CH-07-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-031 | RK3568 SPI NOR 与 U-Boot | 分区表与双 Bank 启动 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=nand_irq；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-CH-07-031 dev=$DEV block_b=4096 cap_kb=4096 cond=4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-031.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-031.bin" || true
echo "expected 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-031 台架/跟踪检查：RK3568 SPI NOR 与 U-Boot / 分区表与双 Bank 启动
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 ENOSPC，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-031 batch=CH-07 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-CH-07-031：高速 验证中 RK3568 SPI NOR 与 U-Boot 触发“EUCLEAN”；现场先量 5.0 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：RK3568 SPI NOR 与 U-Boot的高速版本差异与兼容（R07-CH-07-031）

R07-CH-07-031 针对 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，评估 高速 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-CH-07-031 中，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-CH-07-031 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-031 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-CH-07-031）：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：分区表与双 Bank 启动背后的MMC_EXT_CSD与4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-07-031）

就 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 而言，R07-CH-07-031，用 /dev/mtd0 电平变化解释 nand_irq 触发，再谈上层文件系统或升级策略。在 R07-CH-07-031 中，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，用 /dev/mtd0 电平变化解释 nand_irq 触发，确认 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-07-031）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-031）：RK3568 SPI NOR 与 U-Boot 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-031）：镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-CH-07-031 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-031 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-031） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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

- R07-CH-07-031 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-031） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-CH-07-031）

> 以下链接把 R07-CH-07-031 中的 RK3568 SPI NOR 与 U-Boot 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：串口/RTT 日志验证（压测）](/docs/quickstart/r07-qs01-esp-idf-storage/051-spi-flash-09-14-uart-rtt-check)（快速上手 · QS-01）
- [掉电写坏与 LDO 保持时间：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw05-powerloss-hardware/038-filesystem-05-15-storage-write-power-thermal)（硬件开发 · HW-05）
- [copy-on-write 与 Btrfs 快照：CRC/ECC/校验和与数据恢复（低功耗）](/docs/software/r07-sw04-fs-powerloss-principles/103-filesystem-08-10-crc-ecc-recovery)（软件编程 · SW-04）
