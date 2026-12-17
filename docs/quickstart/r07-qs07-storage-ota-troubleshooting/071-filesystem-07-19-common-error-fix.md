---
category: quickstart
description: 空间不足 ENOSPC 排查首例的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-086）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/linux
- new
title: 空间不足 ENOSPC 排查首例：常见报错与修复（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 空间不足 ENOSPC 排查首例：常见报错与修复（对照）

> 一句话结论：先固定 空间不足 ENOSPC 排查首例 的供电、时钟与接口，再谈 常见报错与修复；R07-QS-07-086 给出配置、测量与回归步骤。

R07-QS-07-086 索引：common-error-fix；常见报错与修复；对照；空间不足 ENOSPC 排查首例；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；mount；/dev/ubi0；mmc_irq；EUCLEAN；70f7139edb40；校验 ff9f9aad143ada40ff9ad9bc；指纹 eb151907d3737e5a76bdb4ab。 0xff9f9aad143ada40ff9ad9bc 0xeb151907d3737e5a76bdb4ab 0x70f7139edb40 0xff9f9aad143a70f713。

## 知识点 1：空间不足 ENOSPC 排查首例 · 常见报错与修复：对照结论与边界（R07-QS-07-086）

空间不足 ENOSPC 排查首例 的 常见报错与修复 在 R07-QS-07-086 里，以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。空间不足 ENOSPC 排查首例 在 R07-QS-07-086 里的关键约束是 df 查剩 0 字节，日志无轮转写满 2 MB，读 f_write 返回 FR_DENIED，清最旧日志、加 80% 水位告警与环形覆盖；该约束决定了 常见报错与修复 的可行边界与测量方法。

- 记录号：R07-QS-07-086；对象：空间不足 ENOSPC 排查首例（QS-07 / 文件系统与掉电一致性）。
- 关键约束：df 查剩 0 字节，日志无轮转写满 2 MB，读 f_write 返回 FR_DENIED，清最旧日志、加 80% 水位告警与环形覆盖。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-QS-07-086）。

- R07-QS-07-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空间不足 ENOSPC 排查首例（QS-07）：df 查剩 0 字节，日志无轮转写满 2 MB，读 f_write 返回 FR_DENIED，清最旧日志、加 80% 水位告警与环形覆盖 |
| F2 关键条件 | 块 4096 B×128 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-07-086 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：空间不足 ENOSPC 排查首例的常见报错与修复（R07-QS-07-086）

在 R07-QS-07-086 中，空间不足 ENOSPC 排查首例 的 常见报错与修复，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。R07-QS-07-086 面向 空间不足 ENOSPC 排查首例 的 常见报错与修复，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，这样能解释 EUCLEAN 的出现条件。

- 平台事实（R07-QS-07-086）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-07-086）：空间不足 ENOSPC 排查首例 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-07-086）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-QS-07-086 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-086 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-086） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 空间不足 ENOSPC 排查首例 数据手册为准 |

- R07-QS-07-086 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-07-086） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：空间不足 ENOSPC 排查首例的对照实现与代码（R07-QS-07-086）

在 R07-QS-07-086 中，空间不足 ENOSPC 排查首例 的 常见报错与修复，先执行 fw_setenv 完成最小初始化，失败时按 EUCLEAN 分支记录现场。接线前在 R07-QS-07-086 中用万用表确认 3.3 V 极性与共地、/dev/ubi0 无短路，再上电执行 fw_setenv 初始化。

- 可复现步骤（R07-QS-07-086）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-07-086 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 mount 输出，按 R07-QS-07-086 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-086）。

- 主代码示例（R07-QS-07-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-07-086 | 空间不足 ENOSPC 排查首例 | 常见报错与修复 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/ubi0 irq=mmc_irq；fw_setenv / mount
DEV="/dev/ubi0"
echo "case=R07-QS-07-086 dev=$DEV block_b=4096 cap_kb=512 cond=块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-07-086.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-07-086.bin" || true
echo "expected 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-07-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-086 台架/跟踪检查：空间不足 ENOSPC 排查首例 / 常见报错与修复
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 EIO，再记录 块 4096 B×128 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-07-086 batch=QS-07 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-07-086：对照 验证中 空间不足 ENOSPC 排查首例 触发“EUCLEAN”；现场先量 3.3 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MTD_ERASE_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 4：空间不足 ENOSPC 排查首例验收清单与归档（R07-QS-07-086）

验收 空间不足 ENOSPC 排查首例 时，R07-QS-07-086 至少检查 /dev/ubi0 波形、MTD_ERASE_REG 读回、mmc_irq 计数、文件系统状态与日志五类证据。R07-QS-07-086 面向 空间不足 ENOSPC 排查首例 的 常见报错与修复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-QS-07-086 交付前逐项勾选：
- [ ] 确认 空间不足 ENOSPC 排查首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-07-086 已归档。
- [ ] 核对 R07-QS-07-086 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-086 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-07-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-086）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 空间不足 ENOSPC 排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：常见报错与修复与MMC_EXT_CSD（R07-QS-07-086）

R07-QS-07-086 提醒：错误码 EUCLEAN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 空间不足 ENOSPC 排查首例 的 常见报错与修复，R07-QS-07-086，先量 3.3 V 供电、共地与 /dev/ubi0 电平，恢复后按同一组用例回归。

- R07-QS-07-086 的故障与错误索引：

| 症状/错误线索（R07-QS-07-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-086 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-086）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 6：移植视角：常见报错与修复的另一种实现（R07-QS-07-086）

就 空间不足 ENOSPC 排查首例 的 常见报错与修复 而言，R07-QS-07-086，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-QS-07-086 处理 空间不足 ENOSPC 排查首例 的 常见报错与修复 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EUCLEAN 的错误处理语义。

- R07-QS-07-086 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-086 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-QS-07-086）：核对 /dev/ubi0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：空间不足 ENOSPC 排查首例的常见报错与修复（R07-QS-07-086）

R07-QS-07-086 把 空间不足 ENOSPC 排查首例 的 常见报错与修复 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-QS-07-086 的台架记录中，空间不足 ENOSPC 排查首例 的 常见报错与修复 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-QS-07-086 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-07-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-07-086 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MMC_EXT_CSD。

## 交叉链接（R07-QS-07-086）

> 以下链接把 R07-QS-07-086 中的 空间不足 ENOSPC 排查首例 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch07-linux-soc-storage/012-ota-02-07-fs-support-map)（芯片专栏 · CH-07）
- [深化：QSPI Flash WP 与状态寄存器保护：SPI/QSPI/OSPI 总线与时钟模式（压测）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-035)（硬件开发 · HW-05）
- [深化：故障注入与错误恢复测试：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-012)（软件编程 · SW-07）
