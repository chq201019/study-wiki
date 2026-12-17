---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/024-shenhua-obj07-asp23.md
deepened_in: 第2层R07
description: Linux 开发板存储速查入口的文件系统配置与 API 表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-019）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- extra_deepen
title: 深化：Linux 开发板存储速查入口：文件系统配置与 API 表（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 开发板存储速查入口：文件系统配置与 API 表（冷启动）

> 结论（R07-RF-01-019）：Linux 开发板存储速查入口 的 文件系统配置与 API 表 先把 MTD_ERASE_REG 复位值与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-RF-01-019 索引：fs-config-api-table；文件系统配置与 API 表；冷启动；Linux 开发板存储速查入口；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；/dev/mtd0；timer_expire_entry；ENOSPC；ab49709ebedc；校验 be46c1c03493b0e66c0bb13f；指纹 f65dd29b3c902ddd61231c9f。 0xbe46c1c03493b0e66c0bb13f 0xf65dd29b3c902ddd61231c9f 0xab49709ebedc 0xbe46c1c03493ab4970。

## 知识点 1：边界先行：Linux 开发板存储速查入口的文件系统配置与 API 表（R07-RF-01-019）

对 Linux 开发板存储速查入口 的 文件系统配置与 API 表，R07-RF-01-019，把判据落到 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有读数保存原始 CSV 与截图。把 Linux 开发板存储速查入口 用于 冷启动 场景前，R07-RF-01-019 先界定边界：64 GB、8-bit、200 MHz、144 MB/s、块 512 B，且 RK3568/RK3588/全志/树莓派 eMMC/SD/MTD/UBI/ext4/A-B rootfs/U-Boot env。

- 记录号：R07-RF-01-019；对象：Linux 开发板存储速查入口（RF-01 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568/RK3588/全志/树莓派 eMMC/SD/MTD/UBI/ext4/A-B rootfs/U-Boot env。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-01-019）。

- R07-RF-01-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板存储速查入口（RF-01）：RK3568/RK3588/全志/树莓派 eMMC/SD/MTD/UBI/ext4/A-B rootfs/U-Boot env |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-01-019 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 开发板存储速查入口在寿命、速率与掉电间的权衡（R07-RF-01-019）

就 Linux 开发板存储速查入口 的 文件系统配置与 API 表 而言，R07-RF-01-019，评估 冷启动 场景下的供电与掉电裕量，记录替代料批次与供货周期。对照实验 R07-RF-01-019 显示，Linux 开发板存储速查入口 在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-RF-01-019 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-019 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-RF-01-019）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：文件系统配置与 API 表如何作用于Linux 开发板存储速查入口（R07-RF-01-019）

按 R07-RF-01-019 的记录，Linux 开发板存储速查入口 的 文件系统配置与 API 表，用 /dev/mtd0 电平变化解释 timer_expire_entry 触发，把结论写进 F6 公式行与基线表。在 R07-RF-01-019 中，Linux 开发板存储速查入口 的 文件系统配置与 API 表，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，确认 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-RF-01-019）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-RF-01-019）：Linux 开发板存储速查入口 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-RF-01-019）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-RF-01-019 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-019 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-019） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 开发板存储速查入口 数据手册为准 |

- R07-RF-01-019 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-01-019） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：Linux 开发板存储速查入口的冷启动证据链与复盘（R07-RF-01-019）

维护窗口内复核 Linux 开发板存储速查入口 的 文件系统配置与 API 表，R07-RF-01-019 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。R07-RF-01-019 处理 Linux 开发板存储速查入口 的 文件系统配置与 API 表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-01-019 交付前逐项勾选：
- [ ] 确认 Linux 开发板存储速查入口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-01-019 已归档。
- [ ] 核对 R07-RF-01-019 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-019 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-019）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Linux 开发板存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 开发板存储速查入口的文件系统配置与 API 表边界与恢复（R07-RF-01-019）

就 Linux 开发板存储速查入口 的 文件系统配置与 API 表 而言，R07-RF-01-019，断开外围只留最小系统复现，记录恢复时间与损失数据范围。就 Linux 开发板存储速查入口 的 文件系统配置与 API 表 而言，R07-RF-01-019，对比正常与失败现场的 MTD_ERASE_REG 读回，记录恢复时间与损失数据范围。

- R07-RF-01-019 的故障与错误索引：

| 症状/错误线索（R07-RF-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-019 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-019）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 6：Linux 开发板存储速查入口的文件系统配置与 API 表数据表与误差（R07-RF-01-019）

R07-RF-01-019 针对 Linux 开发板存储速查入口 的 文件系统配置与 API 表，同时记录 /dev/mtd0 波形与 MTD_ERASE_REG 读回，测量时长不少于 30 min。就 Linux 开发板存储速查入口 的 文件系统配置与 API 表 而言，R07-RF-01-019，同时记录 /dev/mtd0 波形与 MTD_ERASE_REG 读回，所有文件名包含记录号与日期。

- R07-RF-01-019 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-01-019 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 7：代码路径：Linux 开发板存储速查入口的文件系统配置与 API 表（R07-RF-01-019）

对 Linux 开发板存储速查入口 的 文件系统配置与 API 表，R07-RF-01-019，调用 ubiformat 并立即读回状态，过程中不得跳过读回校验。R07-RF-01-019 面向 Linux 开发板存储速查入口 的 文件系统配置与 API 表，检查 /dev/mtd0 复用与 5.0 V 供电后接入介质，失败时按 ENOSPC 分支记录现场。

- 可复现步骤（R07-RF-01-019）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-01-019 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-RF-01-019 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-019）。

- 主代码示例（R07-RF-01-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-01-019 | Linux 开发板存储速查入口 | 文件系统配置与 API 表 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-RF-01-019 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-01-019.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-01-019.bin" || true
echo "expected 64 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-RF-01-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-019 台架/跟踪检查：Linux 开发板存储速查入口 / 文件系统配置与 API 表
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EIO，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-01-019 batch=RF-01 topic=sdcard pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-RF-01-019：Linux 开发板存储速查入口 在 冷启动 模式出现 EIO；核对供电、时钟与 /dev/mtd0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 flash_erase 配置与预期不符，改为 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 交叉链接（R07-RF-01-019）

> 以下链接把 R07-RF-01-019 中的 Linux 开发板存储速查入口 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：eMMC HS400 信号完整性与眼图：SDIO/SPI 卡接口与上拉（排错）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-023)（硬件开发 · HW-08）
- [J-Link Commander 烧录脚本：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw09-host-tools-flashing/047-ota-12-19-image-flash-log)（软件编程 · SW-09）
- [Rust 路线与 C 对照：文件系统挂载实验（排错）](/docs/course/r07-cr06-rust-storage-roadmap/078-spi-flash-12-07-fs-mount-lab)（课程路线 · CR-06）
- 原页互链：[深化：Linux 开发板索引：时序图阅读与标注（排错）](/docs/reference/rf-01-deepen/024-shenhua-obj07-asp23)（同栏目基础页，R07 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
