---
category: chips
description: Linux MTD/UBI/UBIFS 实战的坏块/ECC/数据保留规格：面向 CH-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-034）。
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
- topic/partition
- partition
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- new
title: Linux MTD/UBI/UBIFS 实战：坏块/ECC/数据保留规格（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux MTD/UBI/UBIFS 实战：坏块/ECC/数据保留规格（低功耗）

> 工程提醒：R07-CH-07-034 要求同时留存固件/SDK 版本、块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-CH-07-034 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；低功耗；Linux MTD/UBI/UBIFS 实战；BOOTCOUNT_ENV；MTD_ERASE_REG；flash_erase；ubiformat；/dev/mtd0；timer_expire_entry；EIO；72b0782904a7；校验 a52352019e8cd783d7db4d11；指纹 dce793160a8fc1d37064cad0。 0xa52352019e8cd783d7db4d11 0xdce793160a8fc1d37064cad0 0x72b0782904a7 0xa52352019e8c72b078。

## 知识点 1：坏块/ECC/数据保留规格落点：Linux MTD/UBI/UBIFS 实战判定口径（R07-CH-07-034）

就 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格 而言，R07-CH-07-034，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。若只保留一条 Linux MTD/UBI/UBIFS 实战 关于 坏块/ECC/数据保留规格 的结论，R07-CH-07-034 认为是先量 /dev/mtd0 与 BOOTCOUNT_ENV 复位值，再谈软件参数调整。

- 记录号：R07-CH-07-034；对象：Linux MTD/UBI/UBIFS 实战（CH-07 / 文件系统与掉电一致性）。
- 关键约束：SPI NAND 128 MB 2048 B 页，UBI PEB 128 KB LEB 126 KB 1000 块，坏块预留 20 块，ubiformat/mount，读写 8 MB/s。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-CH-07-034）。

- R07-CH-07-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/UBI/UBIFS 实战（CH-07）：SPI NAND 128 MB 2048 B 页，UBI PEB 128 KB LEB 126 KB 1000 块，坏块预留 20 块，ubiformat/mount，读写 8 MB/s |
| F2 关键条件 | 块 4096 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-034 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux MTD/UBI/UBIFS 实战在寿命、速率与掉电间的权衡（R07-CH-07-034）

按 R07-CH-07-034 的记录，Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格，用同一组 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。在 R07-CH-07-034 的 低功耗 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-CH-07-034 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-034 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 flash_erase 与 EIO。

- 兼容提醒（R07-CH-07-034）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：坏块/ECC/数据保留规格最终检查：Linux MTD/UBI/UBIFS 实战（R07-CH-07-034）

R07-CH-07-034 面向 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格，确认冷启动 100 次无失败，维护窗口复核上游发布说明。验收 Linux MTD/UBI/UBIFS 实战 时，R07-CH-07-034 至少检查 /dev/mtd0 波形、BOOTCOUNT_ENV 读回、timer_expire_entry 计数、文件系统状态与日志五类证据。

- R07-CH-07-034 交付前逐项勾选：
- [ ] 确认 Linux MTD/UBI/UBIFS 实战 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-034 已归档。
- [ ] 核对 R07-CH-07-034 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-034 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-034）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/UBI/UBIFS 实战 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：Linux MTD/UBI/UBIFS 实战的坏块/ECC/数据保留规格（R07-CH-07-034）

对 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格，R07-CH-07-034，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。R07-CH-07-034 将 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-CH-07-034）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-034 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-CH-07-034 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-034）。

- 主代码示例（R07-CH-07-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-034 | Linux MTD/UBI/UBIFS 实战 | 坏块/ECC/数据保留规格 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-CH-07-034 dev=$DEV block_b=4096 cap_kb=1024 cond=块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-034.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-034.bin" || true
echo "expected 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-034 台架/跟踪检查：Linux MTD/UBI/UBIFS 实战 / 坏块/ECC/数据保留规格
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 块 4096 B×256 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-07-034 batch=CH-07 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-CH-07-034：Linux MTD/UBI/UBIFS 实战 的 低功耗 版本首次运行报 EIO；检查发现 /dev/mtd0 复用与默认配置冲突、BOOTCOUNT_ENV 写入顺序错误，按 ubiformat→flash_erase 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的Linux MTD/UBI/UBIFS 实战（R07-CH-07-034）

就 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格 而言，R07-CH-07-034，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格 在 R07-CH-07-034 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32，不把计算值冒充实测波形。

- R07-CH-07-034 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-07-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-07-034 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 6：Linux MTD/UBI/UBIFS 实战原理与坏块/ECC/数据保留规格机制（R07-CH-07-034）

状态机视角（R07-CH-07-034）：Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格 要覆盖上电、配置、读写、提交与恢复五类事件，EIO 只是可观测表象之一。R07-CH-07-034 针对 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-CH-07-034）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-034）：Linux MTD/UBI/UBIFS 实战 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-CH-07-034）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-CH-07-034 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-07-034 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-034） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux MTD/UBI/UBIFS 实战 数据手册为准 |

- R07-CH-07-034 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-034） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：排错路径：坏块/ECC/数据保留规格与MTD_ERASE_REG（R07-CH-07-034）

当 Linux MTD/UBI/UBIFS 实战 读数跳动或挂载失败，R07-CH-07-034 优先检查去耦与地回流，再核对 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 是否越界。R07-CH-07-034 面向 Linux MTD/UBI/UBIFS 实战 的 坏块/ECC/数据保留规格，先量 5.0 V 供电、共地与 /dev/mtd0 电平，将结论补进本页故障树。

- R07-CH-07-034 的故障与错误索引：

| 症状/错误线索（R07-CH-07-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-034 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-034）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-CH-07-034）

> 以下链接把 R07-CH-07-034 中的 Linux MTD/UBI/UBIFS 实战 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：坏块导致写入失败排查首例：坏块与 ECC 首例（排错）](/docs/quickstart/r07-qs-07-deepen/r07-deepen-qs-07-007)（快速上手 · QS-07）
- [QSPI PSRAM 与存储总线共享：SPI/QSPI/OSPI 总线与时钟模式（清单）](/docs/hardware/r07-hw07-external-usb-storage/090-spi-flash-06-02-spi-qspi-mode)（硬件开发 · HW-07）
- [深化：Grafana 面板：抽象设计与接口隔离（清单）](/docs/software/sw-09-deepen/001-shenhua-obj12-asp16)（软件编程 · SW-09）
