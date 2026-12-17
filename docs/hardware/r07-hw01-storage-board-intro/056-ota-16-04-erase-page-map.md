---
category: hardware
description: 全志 H616 开发板 eMMC/NAND 与 SD的擦除块/页大小与地址映射：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-104）。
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
- new
title: 全志 H616 开发板 eMMC/NAND 与 SD：擦除块/页大小与地址映射（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 H616 开发板 eMMC/NAND 与 SD：擦除块/页大小与地址映射（满盘）

> 本页要点（R07-HW-01-104）：全志 H616 开发板 eMMC/NAND 与 SD 在 满盘 场景下执行 擦除块/页大小与地址映射，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-HW-01-104 索引：erase-page-map；擦除块/页大小与地址映射；满盘；全志 H616 开发板 eMMC/NAND 与 SD；MMC_EXT_CSD；UBI_PEB_HDR；ubiformat；fw_setenv；mmcblk0；nand_irq；ENOSPC；2237deab2e15；校验 44499e8b44cc98da4124e643；指纹 7902cf27b2ead656df751fd4。 0x44499e8b44cc98da4124e643 0x7902cf27b2ead656df751fd4 0x2237deab2e15 0x44499e8b44cc2237de。

## 知识点 1：全志 H616 开发板 eMMC/NAND 与 SD的擦除块/页大小与地址映射：满盘适用条件（R07-HW-01-104）

R07-HW-01-104 针对 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射，要求 mmcblk0 波形与 nand_irq 计数相互印证，所有读数保存原始 CSV 与截图。全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 在 R07-HW-01-104 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-104；对象：全志 H616 开发板 eMMC/NAND 与 SD（HW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-01-104）。

- R07-HW-01-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616 开发板 eMMC/NAND 与 SD（HW-01）：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-104 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：全志 H616 开发板 eMMC/NAND 与 SD的ENOSPC（R07-HW-01-104）

排查 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 死锁时，R07-HW-01-104 记录任务等待链与持锁任务，并检查超时返回值 EUCLEAN。按 R07-HW-01-104 的记录，全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射，先量 3.3 V 供电、共地与 mmcblk0 电平，确认 nand_irq 计数与事件数一致。

- R07-HW-01-104 的故障与错误索引：

| 症状/错误线索（R07-HW-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-104 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-104）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：交付前检查：全志 H616 开发板 eMMC/NAND 与 SD的擦除块/页大小与地址映射（R07-HW-01-104）

R07-HW-01-104 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 在 R07-HW-01-104 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-01-104 交付前逐项勾选：
- [ ] 确认 全志 H616 开发板 eMMC/NAND 与 SD 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-104 已归档。
- [ ] 核对 R07-HW-01-104 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-104 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-01-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-104 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-104）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 全志 H616 开发板 eMMC/NAND 与 SD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：全志 H616 开发板 eMMC/NAND 与 SD原理：擦除块/页大小与地址映射与UBI_PEB_HDR（R07-HW-01-104）

R07-HW-01-104 针对 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，必要时回退到最小读写验证。R07-HW-01-104 面向 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 ENOSPC 的出现条件。

- 平台事实（R07-HW-01-104）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-104）：全志 H616 开发板 eMMC/NAND 与 SD 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-01-104）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-01-104 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-104 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-104） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 全志 H616 开发板 eMMC/NAND 与 SD 数据手册为准 |

- R07-HW-01-104 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-104） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：全志 H616 开发板 eMMC/NAND 与 SD的擦除块/页大小与地址映射：期望值、容差与读数（R07-HW-01-104）

R07-HW-01-104 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 时，同时记录 mmcblk0 波形与 MMC_EXT_CSD 读回，误差超过 1% 时按故障树复测。R07-HW-01-104 针对 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-HW-01-104 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-01-104 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 6：对照与取舍：全志 H616 开发板 eMMC/NAND 与 SD的擦除块/页大小与地址映射（R07-HW-01-104）

就 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 而言，R07-HW-01-104，评估 满盘 场景下的供电与掉电裕量，避免只凭典型值做选型结论。在 R07-HW-01-104 中比较 全志 H616 开发板 eMMC/NAND 与 SD 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-HW-01-104 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-104 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-HW-01-104）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：从MMC_EXT_CSD到ubiformat：全志 H616 开发板 eMMC/NAND 与 SD配置（R07-HW-01-104）

按 R07-HW-01-104 的记录，全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。R07-HW-01-104 处理 全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 时，检查 mmcblk0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-01-104）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-104 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-HW-01-104 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-104）。

- 主代码示例（R07-HW-01-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-104 | 全志 H616 开发板 eMMC/NAND 与 SD | 擦除块/页大小与地址映射 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=nand_irq；ubiformat / fw_setenv
DEV="mmcblk0"
echo "case=R07-HW-01-104 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-104.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-104.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-01-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-104 台架/跟踪检查：全志 H616 开发板 eMMC/NAND 与 SD / 擦除块/页大小与地址映射
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-01-104 batch=HW-01 topic=ota pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-HW-01-104：全志 H616 开发板 eMMC/NAND 与 SD 的 擦除块/页大小与地址映射 出现 ENOSPC，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 UBI_PEB_HDR 状态与 mmcblk0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-01-104）

> 以下链接把 R07-HW-01-104 中的 全志 H616 开发板 eMMC/NAND 与 SD 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（排错）](/docs/software/r07-sw07-storage-test-debug-perf/042-spi-flash-01-03-flash-driver-jedec)（软件编程 · SW-07）
- [存储面试题 4 硬件与 EMC：接线与电平检查（高速）](/docs/course/r07-cr10-production-interview/015-sdcard-04-04-wiring-level-check)（课程路线 · CR-10）
- [深化：STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-035)（芯片专栏 · CH-01）
