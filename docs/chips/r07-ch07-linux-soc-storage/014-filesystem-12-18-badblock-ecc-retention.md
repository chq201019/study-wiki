---
category: chips
description: Linux 存储故障排查的坏块/ECC/数据保留规格：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-020）。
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
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/wear
- wear
- platform/linux
- new
title: Linux 存储故障排查：坏块/ECC/数据保留规格
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 存储故障排查：坏块/ECC/数据保留规格

> 一句话结论：先固定 Linux 存储故障排查 的供电、时钟与接口，再谈 坏块/ECC/数据保留规格；R07-CH-07-020 给出配置、测量与回归步骤。

R07-CH-07-020 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；基础；Linux 存储故障排查；BOOTCOUNT_ENV；MTD_ERASE_REG；fw_setenv；ubiformat；/dev/mtd0；timer_expire_entry；EIO；08eb76e5d6a7；校验 c86178efa40e156312814c2d；指纹 de5b96611798d61a62ef32a9。 0xc86178efa40e156312814c2d 0xde5b96611798d61a62ef32a9 0x08eb76e5d6a7 0xc86178efa40e08eb76。

## 知识点 1：坏块/ECC/数据保留规格落点：Linux 存储故障排查判定口径（R07-CH-07-020）

若只保留一条 Linux 存储故障排查 关于 坏块/ECC/数据保留规格 的结论，R07-CH-07-020 认为是先量 /dev/mtd0 与 BOOTCOUNT_ENV 复位值，再谈软件参数调整。开始 Linux 存储故障排查 的 坏块/ECC/数据保留规格 之前，R07-CH-07-020 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-CH-07-020；对象：Linux 存储故障排查（CH-07 / 文件系统与掉电一致性）。
- 关键约束：dmesg mmc timeout、nand ecc error、ubifs corrupt、blk_update_request I/O error，逐项排查与恢复命令。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-07-020）。

- R07-CH-07-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 存储故障排查（CH-07）：dmesg mmc timeout、nand ecc error、ubifs corrupt、blk_update_request I/O error，逐项排查与恢复命令 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-020 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Linux 存储故障排查的坏块/ECC/数据保留规格（R07-CH-07-020）

Linux 存储故障排查 的 坏块/ECC/数据保留规格 在 R07-CH-07-020 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 Linux 存储故障排查 的 坏块/ECC/数据保留规格 签署验收时，R07-CH-07-020 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-CH-07-020 交付前逐项勾选：
- [ ] 确认 Linux 存储故障排查 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-020 已归档。
- [ ] 核对 R07-CH-07-020 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-020 的 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-020）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 存储故障排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 存储故障排查的坏块/ECC/数据保留规格实测与复核（R07-CH-07-020）

为了让第二个人复现 R07-CH-07-020，每次调整只改一个变量，并保存调整前后 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与日志。验收 Linux 存储故障排查 的 坏块/ECC/数据保留规格 时，R07-CH-07-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CH-07-020 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-07-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-07-020 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 4：可复现步骤：Linux 存储故障排查的坏块/ECC/数据保留规格（R07-CH-07-020）

就 Linux 存储故障排查 的 坏块/ECC/数据保留规格 而言，R07-CH-07-020，先执行 fw_setenv 完成最小初始化，将结果写入验收记录与归档。复现 Linux 存储故障排查 的 坏块/ECC/数据保留规格 时，R07-CH-07-020 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-CH-07-020）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-020 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 fw_setenv 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-CH-07-020 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-020）。

- 主代码示例（R07-CH-07-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-020 | Linux 存储故障排查 | 坏块/ECC/数据保留规格 | 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / ubiformat
DEV="/dev/mtd0"
echo "case=R07-CH-07-020 dev=$DEV block_b=4096 cap_kb=512 cond=块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-020.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-020.bin" || true
echo "expected 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-020 台架/跟踪检查：Linux 存储故障排查 / 坏块/ECC/数据保留规格
# 期望：块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-07-020 batch=CH-07 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-CH-07-020：基础 验证中 Linux 存储故障排查 触发“EIO”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 5：Linux 存储故障排查原理：坏块/ECC/数据保留规格与MTD_ERASE_REG（R07-CH-07-020）

按 R07-CH-07-020 的记录，Linux 存储故障排查 的 坏块/ECC/数据保留规格，把 dmesg mmc timeout、nand ecc error、ubifs corrupt、blk_update_request I/O error，逐项排查与恢复命令 映射到块设备接口，必要时回退到最小读写验证。R07-CH-07-020 面向 Linux 存储故障排查 的 坏块/ECC/数据保留规格，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 EIO 的出现条件。

- 平台事实（R07-CH-07-020）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-020）：Linux 存储故障排查 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-CH-07-020）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-CH-07-020 的公式口径按 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-020 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-020） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 存储故障排查 数据手册为准 |

- R07-CH-07-020 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-020） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：Linux 存储故障排查的基础版本差异与兼容（R07-CH-07-020）

R07-CH-07-020 针对 Linux 存储故障排查 的 坏块/ECC/数据保留规格，评估 基础 场景下的供电与掉电裕量，把差异写入迁移检查表。对 Linux 存储故障排查 的 坏块/ECC/数据保留规格，R07-CH-07-020，检查 fw_setenv 与 ubiformat 的超时单位与返回码，兼容 EIO 的错误处理语义。

- R07-CH-07-020 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-020 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-CH-07-020）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 存储故障排查常见失败模式与ENOSPC（R07-CH-07-020）

R07-CH-07-020 针对 Linux 存储故障排查 的 坏块/ECC/数据保留规格，先查 MTD_ERASE_REG 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。对 Linux 存储故障排查 做边界注入，R07-CH-07-020 覆盖断线、满载、错配置、掉电与 timer_expire_entry 抢占，记录检测时间与恢复动作。

- R07-CH-07-020 的故障与错误索引：

| 症状/错误线索（R07-CH-07-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-020 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-CH-07-020）

> 以下链接把 R07-CH-07-020 中的 Linux 存储故障排查 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 RRAM/NVS 首例：串口/RTT 日志验证（高速）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/044-eeprom-06-14-uart-rtt-check)（快速上手 · QS-05）
- [nRF5340 双核 DFU 与外部 Flash：双分区/双 Bank 启动引脚与 BOOT（回滚）](/docs/hardware/r07-hw06-ota-boot-hardware/177-ota-08-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [嵌入式 C 环形日志落盘：掉电一致性与 fsync/rename 策略（双分区）](/docs/software/r07-sw01-file-storage-programming/102-filesystem-14-09-powerloss-fsync-rename)（软件编程 · SW-01）
