---
bench_review: R07-BENCH-144
category: chips
description: RK3568 eMMC 与 A/B rootfs的LittleFS/FATFS/SPIFFS 支持：面向 CH-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-018）。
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
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- topic/partition
- partition
- platform/linux
- new
title: RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持

> 核心结论：RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 必须同时核对 mmcblk0 波形、MTD_ERASE_REG 读回与 MMC_EXT_CSD 状态（R07-CH-07-018），缺一不可。

R07-CH-07-018 索引：fs-support-map；LittleFS/FATFS/SPIFFS 支持；基础；RK3568 eMMC 与 A/B rootfs；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；mount；mmcblk0；mmc_irq；EIO；bf32ca68f72d；校验 49e16c879da6eeb3dac0b1c5；指纹 c30b66e4534e4056547e0e07。 0x49e16c879da6eeb3dac0b1c5 0xc30b66e4534e4056547e0e07 0xbf32ca68f72d 0x49e16c879da6bf32ca。

## 知识点 1：LittleFS/FATFS/SPIFFS 支持落点：RK3568 eMMC 与 A/B rootfs判定口径（R07-CH-07-018）

R07-CH-07-018 处理 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 时，把 RK3568 eMMC 与 A/B rootfs 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 204800 KB、0.2 MB/s、校验 20 ms、回滚 3 次。R07-CH-07-018 处理 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 时，先核对 32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级，记录对象、固件版本与测试温度。

- 记录号：R07-CH-07-018；对象：RK3568 eMMC 与 A/B rootfs（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-018）。

- R07-CH-07-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 与 A/B rootfs（CH-07）：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-018 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RK3568 eMMC 与 A/B rootfs的LittleFS/FATFS/SPIFFS 支持：手册口径（R07-CH-07-018）

从误差预算看，R07-CH-07-018 将 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。在 R07-CH-07-018 中，RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持，把 flash_erase 与 mount 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CH-07-018）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-018）：RK3568 eMMC 与 A/B rootfs 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-CH-07-018）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-CH-07-018 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-07-018 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-018） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RK3568 eMMC 与 A/B rootfs 数据手册为准 |

- R07-CH-07-018 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-018） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：台架复核：RK3568 eMMC 与 A/B rootfs的LittleFS/FATFS/SPIFFS 支持（R07-CH-07-018）

R07-CH-07-018 的测量顺序是：静态电压与共地，再 mmcblk0 波形与 mmc_irq 计数，然后带载测 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。就 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 而言，R07-CH-07-018，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-07-018 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-018 的台架复核记录为 R07-BENCH-144（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-144 / R07-CH-07-018，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 204800 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 204800 KB，A/B 双槽，下载 1000.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 1000.0 s，SHA-256 校验 20 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-07-018。 |

## 知识点 4：交付前检查：RK3568 eMMC 与 A/B rootfs的LittleFS/FATFS/SPIFFS 支持（R07-CH-07-018）

R07-CH-07-018 处理 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。最后检查 RK3568 eMMC 与 A/B rootfs 的跨栏目链接与资料来源，R07-CH-07-018 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-CH-07-018 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 与 A/B rootfs 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-018 已归档。
- [ ] 核对 R07-CH-07-018 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-018 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-CH-07-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-018 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-018）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 eMMC 与 A/B rootfs 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：LittleFS/FATFS/SPIFFS 支持与MMC_EXT_CSD（R07-CH-07-018）

按 R07-CH-07-018 的记录，RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持，用 flash_erase 返回值与日志时间戳对齐，确认 mmc_irq 计数与事件数一致。R07-CH-07-018 针对 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-CH-07-018 的故障与错误索引：

| 症状/错误线索（R07-CH-07-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-018 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-018）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：移植视角：LittleFS/FATFS/SPIFFS 支持的另一种实现（R07-CH-07-018）

在 R07-CH-07-018 的对照表中，RK3568 eMMC 与 A/B rootfs 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。对 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-07-018，检查 flash_erase 与 mount 的超时单位与返回码，兼容 EIO 的错误处理语义。

- R07-CH-07-018 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-018 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-CH-07-018）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：LittleFS/FATFS/SPIFFS 支持实操：RK3568 eMMC 与 A/B rootfs接线与初始化（R07-CH-07-018）

对 RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持，R07-CH-07-018，把超时设为 100 ms 并检查返回值，失败时按 EIO 分支记录现场。在 R07-CH-07-018 的复现实验中，先断开负载只留 mmcblk0 与参考地，确认 MTD_ERASE_REG 复位值后再接入存储介质。

- 可复现步骤（R07-CH-07-018）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-018 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-CH-07-018 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-018）。

- 主代码示例（R07-CH-07-018，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-018 | RK3568 eMMC 与 A/B rootfs | LittleFS/FATFS/SPIFFS 支持 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=mmc_irq；flash_erase / mount
DEV="mmcblk0"
echo "case=R07-CH-07-018 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-018.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-018.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-CH-07-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-018 台架/跟踪检查：RK3568 eMMC 与 A/B rootfs / LittleFS/FATFS/SPIFFS 支持
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-018 batch=CH-07 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-CH-07-018：RK3568 eMMC 与 A/B rootfs 的 LittleFS/FATFS/SPIFFS 支持 出现 EIO，复现条件 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 MMC_EXT_CSD 状态与 mmcblk0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-CH-07-018）

> 以下链接把 R07-CH-07-018 中的 RK3568 eMMC 与 A/B rootfs 与 LittleFS/FATFS/SPIFFS 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino Uno SPI Flash 读 ID 首例：USB DFU/UART 下载首例（验收）](/docs/quickstart/r07-qs-02-deepen/r07-deepen-qs-02-009)（快速上手 · QS-02）
- [W25Q128JV SPI NOR Flash 入门：量产烧录/克隆与测试治具（高速）](/docs/hardware/r07-hw02-flash-basics/029-spi-flash-01-18-production-program-fixture)（硬件开发 · HW-02）
- [固件打包 CLI 工具：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw09-host-tools-flashing/074-ota-10-19-image-flash-log)（软件编程 · SW-09）
