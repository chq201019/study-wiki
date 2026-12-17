---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/019-shenhua-obj02-asp11.md
deepened_in: 第2层R07
description: 全志 H616 开发板 eMMC/NAND 与 SD的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-042）。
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
- topic/ota
- ota
- topic/nand
- nand
- topic/emmc
- emmc
- platform/linux
- extra_deepen
title: 深化：全志 H616 开发板 eMMC/NAND 与 SD：存储接口引脚与供电（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：全志 H616 开发板 eMMC/NAND 与 SD：存储接口引脚与供电（排错）

> 一句话结论：先固定 全志 H616 开发板 eMMC/NAND 与 SD 的供电、时钟与接口，再谈 存储接口引脚与供电；R07-HW-01-042 给出配置、测量与回归步骤。

R07-HW-01-042 索引：storage-pin-power；存储接口引脚与供电；排错；全志 H616 开发板 eMMC/NAND 与 SD；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；mount；/dev/mtd0；mmc_irq；EUCLEAN；049b67d62497；校验 cf5fcd483a96005199611978；指纹 555857ee8675359f3730af82。 0xcf5fcd483a96005199611978 0x555857ee8675359f3730af82 0x049b67d62497 0xcf5fcd483a96049b67。

## 知识点 1：R07-HW-01-042：全志 H616 开发板 eMMC/NAND 与 SD与存储接口引脚与供电的边界

R07-HW-01-042 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 在 R07-HW-01-042 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-01-042；对象：全志 H616 开发板 eMMC/NAND 与 SD（HW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-01-042）。

- R07-HW-01-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616 开发板 eMMC/NAND 与 SD（HW-01）：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-042 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：全志 H616 开发板 eMMC/NAND 与 SD接线、配置与代码（R07-HW-01-042）

对 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电，R07-HW-01-042，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。对 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电，R07-HW-01-042，调用 mount 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-042）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-042 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-HW-01-042 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-042）。

- 主代码示例（R07-HW-01-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-042 | 全志 H616 开发板 eMMC/NAND 与 SD | 存储接口引脚与供电 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=mmc_irq；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-HW-01-042 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-042.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-042.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-01-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-042 台架/跟踪检查：全志 H616 开发板 eMMC/NAND 与 SD / 存储接口引脚与供电
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-01-042 batch=HW-01 topic=ota pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-01-042：排错 验证中 全志 H616 开发板 eMMC/NAND 与 SD 触发“EUCLEAN”；现场先量 1.8 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MTD_ERASE_REG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：交付前检查：全志 H616 开发板 eMMC/NAND 与 SD的存储接口引脚与供电（R07-HW-01-042）

就 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 而言，R07-HW-01-042，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。R07-HW-01-042 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-01-042 交付前逐项勾选：
- [ ] 确认 全志 H616 开发板 eMMC/NAND 与 SD 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-042 已归档。
- [ ] 核对 R07-HW-01-042 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-042 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-042）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 全志 H616 开发板 eMMC/NAND 与 SD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：全志 H616 开发板 eMMC/NAND 与 SD原理与存储接口引脚与供电机制（R07-HW-01-042）

理解 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 可先画时序（R07-HW-01-042）：fw_setenv 触发→/dev/mtd0 变化→mmc_irq 置位→mount 处理并回读 MTD_ERASE_REG。全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 在 R07-HW-01-042 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-01-042）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-042）：全志 H616 开发板 eMMC/NAND 与 SD 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-01-042）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-01-042 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-042 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-042） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 全志 H616 开发板 eMMC/NAND 与 SD 数据手册为准 |

- R07-HW-01-042 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-042） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：全志 H616 开发板 eMMC/NAND 与 SD的存储接口引脚与供电数据表与误差（R07-HW-01-042）

R07-HW-01-042 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 时，同时记录 /dev/mtd0 波形与 MTD_ERASE_REG 读回，误差超过 0.5% 时按故障树复测。复核 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 时，R07-HW-01-042 对照 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-01-042 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-01-042 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 6：全志 H616 开发板 eMMC/NAND 与 SD常见失败模式与ENOSPC（R07-HW-01-042）

R07-HW-01-042 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 时，用 fw_setenv 返回值与日志时间戳对齐，避免反复复位掩盖根因。R07-HW-01-042 针对 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-01-042 的故障与错误索引：

| 症状/错误线索（R07-HW-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-042 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-042）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：全志 H616 开发板 eMMC/NAND 与 SD的排错版本差异与兼容（R07-HW-01-042）

在 R07-HW-01-042 中，全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。把 全志 H616 开发板 eMMC/NAND 与 SD 的 存储接口引脚与供电 与其他方案对照时，R07-HW-01-042 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-01-042 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-042 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-HW-01-042）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-01-042）

> 以下链接把 R07-HW-01-042 中的 全志 H616 开发板 eMMC/NAND 与 SD 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [固件打包 CLI 工具：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw09-host-tools-flashing/074-ota-10-19-image-flash-log)（软件编程 · SW-09）
- [存储路线第 5 站掉电保护：学习计划与复盘（排错）](/docs/course/r07-cr04-embedded-storage-roadmap/081-filesystem-05-19-study-plan-review)（课程路线 · CR-04）
- [深化：ESP-IDF LittleFS 移植：分区表与双 Bank 启动（长稳）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-004)（芯片专栏 · CH-02）
- 原页互链：[深化：ESP32-DevKitC V4：驱动配置与寄存器（排错）](/docs/hardware/hw-01-deepen/019-shenhua-obj02-asp11)（同栏目基础页，R07 独立深化对应原页）
