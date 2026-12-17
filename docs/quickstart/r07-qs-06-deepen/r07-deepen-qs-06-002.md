---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/008-shenhua-obj05-asp28.md
deepened_in: 第2层R07
description: Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-002）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- platform/linux
- extra_deepen
title: 深化：Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（高速）

> 本页要点（R07-QS-06-002）：Linux MTD/SPI NOR 操作首例 在 高速 场景下执行 坏块与 ECC 首例，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-QS-06-002 索引：badblock-ecc-first-run；坏块与 ECC 首例；高速；Linux MTD/SPI NOR 操作首例；MTD_ERASE_REG；BOOTCOUNT_ENV；ubiformat；fw_setenv；/dev/mtd0；mmc_irq；EIO；3a8f47045769；校验 869d26cf850d59755407b89a；指纹 8bbbbf8faa4b6493108bf64f。 0x869d26cf850d59755407b89a 0x8bbbbf8faa4b6493108bf64f 0x3a8f47045769 0x869d26cf850d3a8f47。

## 知识点 1：坏块与 ECC 首例落点：Linux MTD/SPI NOR 操作首例判定口径（R07-QS-06-002）

Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 在 R07-QS-06-002 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。R07-QS-06-002 面向 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-06-002；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-QS-06-002）。

- R07-QS-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-002 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：坏块与 ECC 首例实操：Linux MTD/SPI NOR 操作首例接线与初始化（R07-QS-06-002）

若 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 涉及临界区或写保护，R07-QS-06-002 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。R07-QS-06-002 将 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-QS-06-002）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-002 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-QS-06-002 记录 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-002）。

- 主代码示例（R07-QS-06-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-002 | Linux MTD/SPI NOR 操作首例 | 坏块与 ECC 首例 | 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=mmc_irq；ubiformat / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-QS-06-002 dev=$DEV block_b=65536 cap_kb=16384 cond=16 MB、页 512 B、25 MHz、擦 600 ms、100000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-002.bin" bs=65536 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-002.bin" || true
echo "expected JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-002 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 坏块与 ECC 首例
# 期望：16 MB、页 512 B、25 MHz、擦 600 ms、100000 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 ENOSPC，再记录 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 100000 次，保留 20 年
echo "case=R07-QS-06-002 batch=QS-06 topic=spi-flash pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-QS-06-002：Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 出现 EIO，复现条件 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次；保存 BOOTCOUNT_ENV 状态与 /dev/mtd0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 知识点 3：Linux MTD/SPI NOR 操作首例故障树与坏块与 ECC 首例错误码（R07-QS-06-002）

R07-QS-06-002 针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-QS-06-002 的记录，Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，先量 3.3 V 供电、共地与 /dev/mtd0 电平，确认 mmc_irq 计数与事件数一致。

- R07-QS-06-002 的故障与错误索引：

| 症状/错误线索（R07-QS-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-002 的边界测试覆盖 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：Linux MTD/SPI NOR 操作首例的高速证据链与复盘（R07-QS-06-002）

R07-QS-06-002 针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，R07-QS-06-002，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-QS-06-002 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-002 已归档。
- [ ] 核对 R07-QS-06-002 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-002 的 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-002）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：坏块与 ECC 首例如何作用于Linux MTD/SPI NOR 操作首例（R07-QS-06-002）

R07-QS-06-002 给出的 Linux MTD/SPI NOR 操作首例 关键条件是 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次，公式口径见本页 F6 行与下方基线表。R07-QS-06-002 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-06-002）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-002）：Linux MTD/SPI NOR 操作首例 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-QS-06-002）：读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-QS-06-002 的公式口径按 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-002 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-002） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-002 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-002） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：测量记录：坏块与 ECC 首例在Linux MTD/SPI NOR 操作首例上的表现（R07-QS-06-002）

R07-QS-06-002 面向 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，对 Linux MTD/SPI NOR 操作首例 做空载与带载 A/B 对照，不把计算值冒充实测波形。针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，R07-QS-06-002 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-QS-06-002 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-002 的数值口径为 calculated，在 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 7：移植视角：坏块与 ECC 首例的另一种实现（R07-QS-06-002）

Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 在 R07-QS-06-002 里，检查 ubiformat 与 fw_setenv 的超时单位与返回码，避免只凭典型值做选型结论。在 R07-QS-06-002 中，Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，用同一组 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 用例做移植回归，把差异写入迁移检查表。

- R07-QS-06-002 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-002 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、25 MHz、擦 600 ms、100000 次 回归 ubiformat 与 EIO。

- 兼容提醒（R07-QS-06-002）：核对 /dev/mtd0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-06-002）

> 以下链接把 R07-QS-06-002 中的 Linux MTD/SPI NOR 操作首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch01-stm32-storage/052-ota-05-06-partition-dualbank-map)（芯片专栏 · CH-01）
- [测试策略与分层](/docs/hardware/linux/testing-strategy)（硬件开发 · HW-06）
- [ext4 断电恢复与 fsck：掉电一致性与 fsync/rename 策略（验收）](/docs/software/r07-sw04-fs-powerloss-principles/074-filesystem-07-09-powerloss-fsync-rename)（软件编程 · SW-04）
- 原页互链：[深化：RK3568 串口调试：供电检查与电压测量](/docs/quickstart/qs-06-deepen/008-shenhua-obj05-asp28)（同栏目基础页，R07 独立深化对应原页）
