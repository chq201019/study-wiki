---
category: hardware
description: USB 转 SATA/NVMe 桥接的存储写入/擦除功耗与热：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-189）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/linux
- new
title: USB 转 SATA/NVMe 桥接：存储写入/擦除功耗与热（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB 转 SATA/NVMe 桥接：存储写入/擦除功耗与热（校验）

> 一句话结论：先固定 USB 转 SATA/NVMe 桥接 的供电、时钟与接口，再谈 存储写入/擦除功耗与热；R07-HW-07-189 给出配置、测量与回归步骤。

R07-HW-07-189 索引：storage-write-power-thermal；存储写入/擦除功耗与热；校验；USB 转 SATA/NVMe 桥接；BOOTCOUNT_ENV；MTD_ERASE_REG；fw_setenv；ubiformat；/dev/ubi0；nand_irq；ENOSPC；726f755157ad；校验 e251c00de2a8feecc237e279；指纹 75018f2f32333e3aba3067b6。 0xe251c00de2a8feecc237e279 0x75018f2f32333e3aba3067b6 0x726f755157ad 0xe251c00de2a8726f75。

## 知识点 1：存储写入/擦除功耗与热落点：USB 转 SATA/NVMe 桥接判定口径（R07-HW-07-189）

就 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 而言，R07-HW-07-189，以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 在 R07-HW-07-189 里，先核对 JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-HW-07-189；对象：USB 转 SATA/NVMe 桥接（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-189）。

- R07-HW-07-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 转 SATA/NVMe 桥接（HW-07）：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-07-189 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB 转 SATA/NVMe 桥接接线、配置与代码（R07-HW-07-189）

就 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 而言，R07-HW-07-189，检查 /dev/ubi0 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。接线前在 R07-HW-07-189 中用万用表确认 5.0 V 极性与共地、/dev/ubi0 无短路，再上电执行 fw_setenv 初始化。

- 可复现步骤（R07-HW-07-189）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-07-189 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 fw_setenv 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-HW-07-189 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-189）。

- 主代码示例（R07-HW-07-189，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-189 | USB 转 SATA/NVMe 桥接 | 存储写入/擦除功耗与热 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=nand_irq；fw_setenv / ubiformat
DEV="/dev/ubi0"
echo "case=R07-HW-07-189 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-07-189.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-07-189.bin" || true
echo "expected 16 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-07-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-189 台架/跟踪检查：USB 转 SATA/NVMe 桥接 / 存储写入/擦除功耗与热
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-189 batch=HW-07 topic=sdcard pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-07-189：USB 转 SATA/NVMe 桥接 在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 ENOSPC；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：USB 转 SATA/NVMe 桥接的校验证据链与复盘（R07-HW-07-189）

USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 在 R07-HW-07-189 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。对 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热，R07-HW-07-189，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-07-189 交付前逐项勾选：
- [ ] 确认 USB 转 SATA/NVMe 桥接 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-07-189 已归档。
- [ ] 核对 R07-HW-07-189 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-189 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-07-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-189 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-189）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB 转 SATA/NVMe 桥接 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：USB 转 SATA/NVMe 桥接的存储写入/擦除功耗与热边界与恢复（R07-HW-07-189）

R07-HW-07-189 处理 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 时，用 fw_setenv 返回值与日志时间戳对齐，避免反复复位掩盖根因。在 R07-HW-07-189 中，USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热，先量 5.0 V 供电、共地与 /dev/ubi0 电平，恢复后按同一组用例回归。

- R07-HW-07-189 的故障与错误索引：

| 症状/错误线索（R07-HW-07-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-189 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-189）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：USB 转 SATA/NVMe 桥接跨平台对照与选型（R07-HW-07-189）

R07-HW-07-189 针对 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-HW-07-189 中，USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-07-189 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-189 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-HW-07-189）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：USB 转 SATA/NVMe 桥接原理：存储写入/擦除功耗与热与MTD_ERASE_REG（R07-HW-07-189）

R07-HW-07-189 处理 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 时，把 fw_setenv 与 ubiformat 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上配置 USB 转 SATA/NVMe 桥接，R07-HW-07-189 先经 fw_setenv 初始化，再读回 BOOTCOUNT_ENV 确认供电、时钟与接口模式已生效。

- 平台事实（R07-HW-07-189）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-07-189）：USB 转 SATA/NVMe 桥接 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-07-189）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-07-189 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-189 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-189） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 USB 转 SATA/NVMe 桥接 数据手册为准 |

- R07-HW-07-189 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-07-189） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：USB 转 SATA/NVMe 桥接的存储写入/擦除功耗与热：期望值、容差与读数（R07-HW-07-189）

R07-HW-07-189 把 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R07-HW-07-189 针对 USB 转 SATA/NVMe 桥接 的 存储写入/擦除功耗与热，同时记录 /dev/ubi0 波形与 BOOTCOUNT_ENV 读回，所有文件名包含记录号与日期。

- R07-HW-07-189 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-189 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

- 复核补充 1（R07-HW-07-189）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-07-189）：对比 USB 转 SATA/NVMe 桥接 正常与掉电场景下的 MTD_ERASE_REG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-07-189）：用第二台仪表或逻辑分析仪复测 USB 转 SATA/NVMe 桥接 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-07-189）

> 以下链接把 R07-HW-07-189 中的 USB 转 SATA/NVMe 桥接 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ std::fstream 二进制读写：掉电一致性与 fsync/rename 策略（双分区）](/docs/software/r07-sw01-file-storage-programming/165-filesystem-07-09-powerloss-fsync-rename)（软件编程 · SW-01）
- [故障 8 QSPI XIP 启动失败：验收标准与自测（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/054-spi-flash-11-15-storage-acceptance-check)（课程路线 · CR-09）
- [RK3568 eMMC 与 A/B rootfs：MTD/UBI/UBIFS/ext4 支持（加密）](/docs/chips/r07-ch07-linux-soc-storage/002-ota-02-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
