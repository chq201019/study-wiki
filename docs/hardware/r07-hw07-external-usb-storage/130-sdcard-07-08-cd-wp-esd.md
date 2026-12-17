---
category: hardware
description: USB 转 SATA/NVMe 桥接的卡检测/写保护/热插拔 ESD：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-173）。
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
title: USB 转 SATA/NVMe 桥接：卡检测/写保护/热插拔 ESD（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB 转 SATA/NVMe 桥接：卡检测/写保护/热插拔 ESD（校验）

> 适用边界：R07-HW-07-173 讨论 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-HW-07-173 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；校验；USB 转 SATA/NVMe 桥接；MMC_EXT_CSD；MTD_ERASE_REG；fw_setenv；mount；/dev/mtd0；mmc_irq；ENOSPC；cf6c09cd2a56；校验 af97d3abeec17a85d8591ee3；指纹 e9442c0766eacd2259d240e9。 0xaf97d3abeec17a85d8591ee3 0xe9442c0766eacd2259d240e9 0xcf6c09cd2a56 0xaf97d3abeec1cf6c09。

## 知识点 1：卡检测/写保护/热插拔 ESD落点：USB 转 SATA/NVMe 桥接判定口径（R07-HW-07-173）

R07-HW-07-173 面向 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，把判据落到 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。R07-HW-07-173 面向 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，先核对 JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-07-173；对象：USB 转 SATA/NVMe 桥接（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-173）。

- R07-HW-07-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 转 SATA/NVMe 桥接（HW-07）：JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-07-173 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB 转 SATA/NVMe 桥接接线、配置与代码（R07-HW-07-173）

R07-HW-07-173 针对 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。R07-HW-07-173 针对 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-07-173）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-07-173 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 fw_setenv 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-HW-07-173 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-173）。

- 主代码示例（R07-HW-07-173，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-07-173 | USB 转 SATA/NVMe 桥接 | 卡检测/写保护/热插拔 ESD | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=mmc_irq；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-HW-07-173 dev=$DEV block_b=512 cap_kb=8388608 cond=8 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-07-173.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-07-173.bin" || true
echo "expected 8 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-07-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-173 台架/跟踪检查：USB 转 SATA/NVMe 桥接 / 卡检测/写保护/热插拔 ESD
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-173 batch=HW-07 topic=sdcard pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-HW-07-173：USB 转 SATA/NVMe 桥接 的 校验 版本首次运行报 ENOSPC；检查发现 /dev/mtd0 复用与默认配置冲突、MMC_EXT_CSD 写入顺序错误，按 mount→fw_setenv 修正并复测。

## 知识点 3：从MMC_EXT_CSD看USB 转 SATA/NVMe 桥接的卡检测/写保护/热插拔 ESD（R07-HW-07-173）

就 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-07-173，把 JMS578 USB3.0-SATA 桥接 5 Gbps，UASP 协议，外接 5 V 1 A 供电，ESD 阵列，掉电前 FLUSH CACHE 防数据丢失 映射到块设备接口，这样能解释 ENOSPC 的出现条件。介质与任务共享时间基准时，R07-HW-07-173 要求先算预算：4-bit@50 MHz、18 MB/s、块 512 B。

- 平台事实（R07-HW-07-173）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-07-173）：USB 转 SATA/NVMe 桥接 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-07-173）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-07-173 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-173 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-173） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 USB 转 SATA/NVMe 桥接 数据手册为准 |

- R07-HW-07-173 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-07-173） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：USB 转 SATA/NVMe 桥接的卡检测/写保护/热插拔 ESD归档与下一步（R07-HW-07-173）

按 R07-HW-07-173 的记录，USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。放行前（R07-HW-07-173）确认 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-HW-07-173 交付前逐项勾选：
- [ ] 确认 USB 转 SATA/NVMe 桥接 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-07-173 已归档。
- [ ] 核对 R07-HW-07-173 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-173 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-07-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-173 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-173）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB 转 SATA/NVMe 桥接 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：USB 转 SATA/NVMe 桥接的卡检测/写保护/热插拔 ESD（R07-HW-07-173）

对照实验 R07-HW-07-173 显示，USB 转 SATA/NVMe 桥接 在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 在 R07-HW-07-173 里，检查 fw_setenv 与 mount 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-HW-07-173 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-173 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-HW-07-173）：核对 /dev/mtd0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的USB 转 SATA/NVMe 桥接（R07-HW-07-173）

R07-HW-07-173 处理 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-HW-07-173 针对 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-07-173 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-173 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 7：USB 转 SATA/NVMe 桥接常见失败模式与EUCLEAN（R07-HW-07-173）

就 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-07-173，先量 5.0 V 供电、共地与 /dev/mtd0 电平，记录恢复时间与损失数据范围。R07-HW-07-173 面向 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD，先量 5.0 V 供电、共地与 /dev/mtd0 电平，将结论补进本页故障树。

- R07-HW-07-173 的故障与错误索引：

| 症状/错误线索（R07-HW-07-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-173 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-173）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

- 复核补充 1（R07-HW-07-173）：把 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-07-173）：在 USB 转 SATA/NVMe 桥接 的 校验 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-HW-07-173）：对 USB 转 SATA/NVMe 桥接 的 卡检测/写保护/热插拔 ESD 再做一次交叉验证，同时记录 /dev/mtd0 波形、MMC_EXT_CSD 读回与 mmc_irq 计数。

## 交叉链接（R07-HW-07-173）

> 以下链接把 R07-HW-07-173 中的 USB 转 SATA/NVMe 桥接 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust OTA 状态机与 A/B 槽：签名校验与安全启动（加密）](/docs/software/r07-sw02-rust-storage/146-ota-11-08-signature-secure-boot)（软件编程 · SW-02）
- [Rust 路线测试与错误处理：测量仪器与判据（压测）](/docs/course/r07-cr06-rust-storage-roadmap/040-filesystem-10-13-storage-measure-criteria)（课程路线 · CR-06）
- [全志 H616/T113 eMMC 与 OTA：MTD/UBI/UBIFS/ext4 支持（高速）](/docs/chips/r07-ch07-linux-soc-storage/004-ota-05-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
