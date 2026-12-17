---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/024-shenhua-obj13-asp07.md
deepened_in: 第2层R07
description: 树莓派 5 SD/microSD 与 USB 启动的存储测试点与仪器探头：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-016）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/secure
- secure
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：树莓派 5 SD/microSD 与 USB 启动：存储测试点与仪器探头（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：树莓派 5 SD/microSD 与 USB 启动：存储测试点与仪器探头（加密）

> 实测导向（R07-HW-01-016）：树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头 采用 calculated 口径，数值条件为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-01-016 索引：storage-testpoint-probe；存储测试点与仪器探头；加密；树莓派 5 SD/microSD 与 USB 启动；MMC_EXT_CSD；BOOTCOUNT_ENV；fw_setenv；mount；mmcblk0；mmc_irq；ENOSPC；005bd7ce542a；校验 b4437f1bf654d1dda1b3bb1d；指纹 36e3795a9841a1aabba7506e。 0xb4437f1bf654d1dda1b3bb1d 0x36e3795a9841a1aabba7506e 0x005bd7ce542a 0xb4437f1bf654005bd7。

## 知识点 1：R07-HW-01-016：树莓派 5 SD/microSD 与 USB 启动与存储测试点与仪器探头的边界

按 R07-HW-01-016 的记录，树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，要求 mmcblk0 波形与 mmc_irq 计数相互印证，任一层不吻合就回到故障树。R07-HW-01-016 面向 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，以 3.3 V 供电与 BOOTCOUNT_ENV 状态为起判条件，与 ENOSPC 的恢复路径一并检查。

- 记录号：R07-HW-01-016；对象：树莓派 5 SD/microSD 与 USB 启动（HW-01 / 文件系统与掉电一致性）。
- 关键约束：BCM2712 四核 A76，microSD UHS-I SDR104 104 MB/s，PCIe 2.0 与 USB 3.0 接 NVMe/U 盘，bootloader 支持网络启动。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-01-016）。

- R07-HW-01-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 SD/microSD 与 USB 启动（HW-01）：BCM2712 四核 A76，microSD UHS-I SDR104 104 MB/s，PCIe 2.0 与 USB 3.0 接 NVMe/U 盘，bootloader 支持网络启动 |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-016 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储测试点与仪器探头最终检查：树莓派 5 SD/microSD 与 USB 启动（R07-HW-01-016）

就 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头 而言，R07-HW-01-016，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-HW-01-016 针对 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-016 交付前逐项勾选：
- [ ] 确认 树莓派 5 SD/microSD 与 USB 启动 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-016 已归档。
- [ ] 核对 R07-HW-01-016 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-016 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-01-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-016）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 树莓派 5 SD/microSD 与 USB 启动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：树莓派 5 SD/microSD 与 USB 启动原理：存储测试点与仪器探头与BOOTCOUNT_ENV（R07-HW-01-016）

按 R07-HW-01-016 的记录，树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，用 mmcblk0 电平变化解释 mmc_irq 触发，把结论写进 F6 公式行与基线表。介质与任务共享时间基准时，R07-HW-01-016 要求先算预算：容量 0.06 MB、fsync 1.5 ms、掉电 500 次。

- 平台事实（R07-HW-01-016）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-016）：树莓派 5 SD/microSD 与 USB 启动 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-01-016）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-01-016 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-016 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-016） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 树莓派 5 SD/microSD 与 USB 启动 数据手册为准 |

- R07-HW-01-016 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-016） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：树莓派 5 SD/microSD 与 USB 启动跨平台对照与选型（R07-HW-01-016）

就 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头 而言，R07-HW-01-016，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。对 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，R07-HW-01-016，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-HW-01-016 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-016 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-HW-01-016）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：树莓派 5 SD/microSD 与 USB 启动：故障定位与保护动作（R07-HW-01-016）

就 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头 而言，R07-HW-01-016，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-HW-01-016 的记录，树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，确认 mmc_irq 计数与事件数一致。

- R07-HW-01-016 的故障与错误索引：

| 症状/错误线索（R07-HW-01-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-016 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：树莓派 5 SD/microSD 与 USB 启动的加密台架与判据（R07-HW-01-016）

在 R07-HW-01-016 的复核表里，树莓派 5 SD/microSD 与 USB 启动 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。就 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头 而言，R07-HW-01-016，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-01-016 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-016 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 7：代码路径：树莓派 5 SD/microSD 与 USB 启动的存储测试点与仪器探头（R07-HW-01-016）

面向 树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，R07-HW-01-016 按下面 加密 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。按 R07-HW-01-016 的记录，树莓派 5 SD/microSD 与 USB 启动 的 存储测试点与仪器探头，按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 MMC_EXT_CSD 与 BOOTCOUNT_ENV，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-016）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-016 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-HW-01-016 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-016）。

- 主代码示例（R07-HW-01-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-016 | 树莓派 5 SD/microSD 与 USB 启动 | 存储测试点与仪器探头 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=mmc_irq；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-HW-01-016 dev=$DEV block_b=512 cap_kb=64 cond=块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-016.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-016.bin" || true
echo "expected 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-01-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-016 台架/跟踪检查：树莓派 5 SD/microSD 与 USB 启动 / 存储测试点与仪器探头
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-01-016 batch=HW-01 topic=filesystem pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-01-016：加密 验证中 树莓派 5 SD/microSD 与 USB 启动 触发“ENOSPC”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 交叉链接（R07-HW-01-016）

> 以下链接把 R07-HW-01-016 中的 树莓派 5 SD/microSD 与 USB 启动 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 日志模式与掉电一致性：镜像制作与烧录/日志读取（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/084-filesystem-01-19-image-flash-log)（软件编程 · SW-04）
- [硬件路线第 5 站掉电检测：学习计划与复盘（长稳）](/docs/course/r07-cr05-hardware-storage-roadmap/006-filesystem-05-19-study-plan-review)（课程路线 · CR-05）
- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（双分区）](/docs/chips/r07-ch06-riscv-domestic-storage/001-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）
- 原页互链：[深化：Arduino Mega 2560：时钟复位与启动配置](/docs/hardware/hw-01-deepen/024-shenhua-obj13-asp07)（同栏目基础页，R07 独立深化对应原页）
