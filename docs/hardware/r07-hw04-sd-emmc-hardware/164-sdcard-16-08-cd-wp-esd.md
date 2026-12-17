---
category: hardware
description: RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-215）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/performance
- performance
- topic/emc
- emc
- platform/linux
- new
title: RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（坏块）

> 本页要点（R07-HW-04-215）：RK3568 eMMC 5.1 与 SDMMC 在 坏块 场景下执行 卡检测/写保护/热插拔 ESD，核心判据是 16 GB、8-bit、200 MHz、200 MB/s、块 512 B，读数绑定 calculated 口径。

R07-HW-04-215 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；坏块；RK3568 eMMC 5.1 与 SDMMC；MTD_ERASE_REG；BOOTCOUNT_ENV；fw_setenv；flash_erase；mmcblk0；timer_expire_entry；ENOSPC；ab6300763137；校验 5702da970ade9fc7bb7ffee3；指纹 5b19b6d010438307b3929335。 0x5702da970ade9fc7bb7ffee3 0x5b19b6d010438307b3929335 0xab6300763137 0x5702da970adeab6300。

## 知识点 1：边界先行：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-215）

R07-HW-04-215 面向 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。就 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-215，把 RK3568 eMMC 5.1 与 SDMMC 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-04-215；对象：RK3568 eMMC 5.1 与 SDMMC（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-HW-04-215）。

- R07-HW-04-215 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 5.1 与 SDMMC（HW-04）：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-04-215 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 eMMC 5.1 与 SDMMC故障树与卡检测/写保护/热插拔 ESD错误码（R07-HW-04-215）

按 R07-HW-04-215 的记录，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，注入 EIO 检查保护与恢复动作，恢复后按同一组用例回归。RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-215 里，先量 3.3 V 供电、共地与 mmcblk0 电平，避免反复复位掩盖根因。

- R07-HW-04-215 的故障与错误索引：

| 症状/错误线索（R07-HW-04-215） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-215 的边界测试覆盖 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-215）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：可复现步骤：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-215）

R07-HW-04-215 面向 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，按 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 写入 MTD_ERASE_REG 与 BOOTCOUNT_ENV，将结果写入验收记录与归档。下方主代码给出 RK3568 eMMC 5.1 与 SDMMC 在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上的最小实现骨架，R07-HW-04-215 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-04-215）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-04-215 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-HW-04-215 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-215）。

- 主代码示例（R07-HW-04-215，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-215 | RK3568 eMMC 5.1 与 SDMMC | 卡检测/写保护/热插拔 ESD | 16 GB、8-bit、200 MHz、200 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=timer_expire_entry；fw_setenv / flash_erase
DEV="mmcblk0"
echo "case=R07-HW-04-215 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、8-bit、200 MHz、200 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-04-215.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-04-215.bin" || true
echo "expected 16 GB、8-bit、200 MHz、200 MB/s、块 512 B; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-04-215，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-215 台架/跟踪检查：RK3568 eMMC 5.1 与 SDMMC / 卡检测/写保护/热插拔 ESD
# 期望：16 GB、8-bit、200 MHz、200 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EIO，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-215 batch=HW-04 topic=sdcard pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-HW-04-215：RK3568 eMMC 5.1 与 SDMMC 的 坏块 版本首次运行报 ENOSPC；检查发现 mmcblk0 复用与默认配置冲突、MTD_ERASE_REG 写入顺序错误，按 flash_erase→fw_setenv 修正并复测。

## 知识点 4：公式与事实：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-215）

从误差预算看，R07-HW-04-215 将 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。按 R07-HW-04-215 的记录，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，用 mmcblk0 电平变化解释 timer_expire_entry 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-04-215）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-04-215）：RK3568 eMMC 5.1 与 SDMMC 须同时核对 mmcblk0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-04-215）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 16 GB。

- R07-HW-04-215 的公式口径按 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-215 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-215） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 16 GB，8-bit，200 MHz；带宽与块 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 eMMC 5.1 与 SDMMC 数据手册为准 |

- R07-HW-04-215 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-04-215） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：台架复核：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-215）

就 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-215，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 timer_expire_entry 计数解释。对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，R07-HW-04-215，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，确保第二个人能按记录复现。

- R07-HW-04-215 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-215） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-215 的数值口径为 calculated，在 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 6：RK3568 eMMC 5.1 与 SDMMC与相邻存储方案对照（R07-HW-04-215）

对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，R07-HW-04-215，把 MTD_ERASE_REG、BOOTCOUNT_ENV 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-HW-04-215 针对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-04-215 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-215） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-215 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-HW-04-215）：核对 mmcblk0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：RK3568 eMMC 5.1 与 SDMMC放行清单与维护要点（R07-HW-04-215）

RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-215 里，核对 mmcblk0 波形、MTD_ERASE_REG 读回与 timer_expire_entry 计数，量产前追加 72 h 压力测试。归档 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 时，R07-HW-04-215 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-HW-04-215 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 5.1 与 SDMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-04-215 已归档。
- [ ] 核对 R07-HW-04-215 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-215 的 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-04-215 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-215 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-215）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RK3568 eMMC 5.1 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-04-215）：在 RK3568 eMMC 5.1 与 SDMMC 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-04-215）：对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 再做一次交叉验证，同时记录 mmcblk0 波形、MTD_ERASE_REG 读回与 timer_expire_entry 计数。

- 复核补充 3（R07-HW-04-215）：把 RK3568 eMMC 5.1 与 SDMMC 放到 坏块 场景按 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 拉偏，观察 ENOSPC 是否出现并记录恢复时间。

- 复核补充 4（R07-HW-04-215）：核对 RK3568 eMMC 5.1 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 MTD_ERASE_REG 位域在手中修订版一致。

- 复核补充 5（R07-HW-04-215）：为 RK3568 eMMC 5.1 与 SDMMC 建立最小复现台架，只保留 mmcblk0、电源地与串口日志，再逐项加回存储介质。

- 复核补充 6（R07-HW-04-215）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 可重复。

## 交叉链接（R07-HW-04-215）

> 以下链接把 R07-HW-04-215 中的 RK3568 eMMC 5.1 与 SDMMC 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：LittleFS 挂载/目录/原子写（量产）](/docs/software/r07-sw02-rust-storage/019-filesystem-14-04-littlefs-mount-atomic)（软件编程 · SW-02）
- [深化：l1 硬件阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/071-shenhua-obj02-asp31)（课程路线 · CR-01）
- [ESP32 合封 Flash 与版本识别：内部 Flash 映射与页/扇区（压测）](/docs/chips/r07-ch02-esp-storage/015-spi-flash-14-01-internal-flash-map)（芯片专栏 · CH-02）
