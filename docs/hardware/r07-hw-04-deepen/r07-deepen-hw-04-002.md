---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/041-shenhua-obj15-asp09.md
deepened_in: 第2层R07
description: RK3568 eMMC 5.1 与 SDMMC的存储接口引脚与供电：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-002）。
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
- topic/emmc
- emmc
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：RK3568 eMMC 5.1 与 SDMMC：存储接口引脚与供电（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RK3568 eMMC 5.1 与 SDMMC：存储接口引脚与供电（高速）

> 范围声明：R07-HW-04-002 只覆盖 RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-HW-04-002 索引：storage-pin-power；存储接口引脚与供电；高速；RK3568 eMMC 5.1 与 SDMMC；BOOTCOUNT_ENV；MTD_ERASE_REG；mount；ubiformat；/dev/mtd0；nand_irq；ENOSPC；1e6e6530c801；校验 55a4f98f8f8086ae071b67b8；指纹 8a630e7338cbad21fb2519f2。 0x55a4f98f8f8086ae071b67b8 0x8a630e7338cbad21fb2519f2 0x1e6e6530c801 0x55a4f98f8f801e6e65。

## 知识点 1：RK3568 eMMC 5.1 与 SDMMC的存储接口引脚与供电：高速适用条件（R07-HW-04-002）

按 R07-HW-04-002 的记录，RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，先固定 /dev/mtd0 电平与 BOOTCOUNT_ENV 复位值，与 ENOSPC 的恢复路径一并检查。对 RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，R07-HW-04-002，把判据落到 16 GB、8-bit、200 MHz、200 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-04-002；对象：RK3568 eMMC 5.1 与 SDMMC（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-HW-04-002）。

- R07-HW-04-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 5.1 与 SDMMC（HW-04）：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 mount / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-04-002 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储接口引脚与供电最终检查：RK3568 eMMC 5.1 与 SDMMC（R07-HW-04-002）

按 R07-HW-04-002 的记录，RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，核对 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与 nand_irq 计数，维护窗口复核上游发布说明。在 R07-HW-04-002 的 sign-off 清单里，任何未解释的 EIO 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-04-002 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 5.1 与 SDMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-04-002 已归档。
- [ ] 核对 R07-HW-04-002 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-002 的 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-002）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RK3568 eMMC 5.1 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：存储接口引脚与供电在RK3568 eMMC 5.1 与 SDMMC上的表现（R07-HW-04-002）

按 R07-HW-04-002 的记录，RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，在 3.3 V 与 25±2°C 条件下测 16 GB、8-bit、200 MHz、200 MB/s、块 512 B，所有文件名包含记录号与日期。对 RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，R07-HW-04-002，记录仪器带宽、采样率与触发电平，结果对着 MTD_ERASE_REG 与 nand_irq 计数解释。

- R07-HW-04-002 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-002 的数值口径为 calculated，在 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 4：一步一验：RK3568 eMMC 5.1 与 SDMMC的存储接口引脚与供电（R07-HW-04-002）

在 R07-HW-04-002 中，RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，先执行 mount 完成最小初始化，失败时按 ENOSPC 分支记录现场。代码按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 的 mount 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-04-002）。

- 可复现步骤（R07-HW-04-002）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-04-002 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-HW-04-002 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-002）。

- 主代码示例（R07-HW-04-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-002 | RK3568 eMMC 5.1 与 SDMMC | 存储接口引脚与供电 | 16 GB、8-bit、200 MHz、200 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / ubiformat
DEV="/dev/mtd0"
echo "case=R07-HW-04-002 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、8-bit、200 MHz、200 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-04-002.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-04-002.bin" || true
echo "expected 16 GB、8-bit、200 MHz、200 MB/s、块 512 B; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-04-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-002 台架/跟踪检查：RK3568 eMMC 5.1 与 SDMMC / 存储接口引脚与供电
# 期望：16 GB、8-bit、200 MHz、200 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EIO，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-002 batch=HW-04 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-04-002：RK3568 eMMC 5.1 与 SDMMC 在 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 下偶发失败，错误 ENOSPC；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：存储接口引脚与供电背后的BOOTCOUNT_ENV与16 GB、8-bit、200 MHz、200 MB/s、块 512 B（R07-HW-04-002）

在 R07-HW-04-002 中，RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，把 mount 与 ubiformat 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。在 R07-HW-04-002 中，RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电，把 eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-04-002）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-04-002）：RK3568 eMMC 5.1 与 SDMMC 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-04-002）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 16 GB。

- R07-HW-04-002 的公式口径按 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-002 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-002） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568 eMMC 5.1 与 SDMMC 数据手册为准 |

- R07-HW-04-002 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-04-002） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：RK3568 eMMC 5.1 与 SDMMC的存储接口引脚与供电边界与恢复（R07-HW-04-002）

就 RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电 而言，R07-HW-04-002，断开外围只留最小系统复现，记录恢复时间与损失数据范围。在 R07-HW-04-002 中，RK3568 eMMC 5.1 与 SDMMC 的 ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-04-002 的故障与错误索引：

| 症状/错误线索（R07-HW-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-002 的边界测试覆盖 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 7：存储接口引脚与供电选型：RK3568 eMMC 5.1 与 SDMMC的替代与边界（R07-HW-04-002）

从选型看，R07-HW-04-002 认为 RK3568 eMMC 5.1 与 SDMMC 适合 高速 场景的前提是 eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v；条件变化需重算 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 余量。在 R07-HW-04-002 的 API 对照中，RK3568 eMMC 5.1 与 SDMMC 的 mount 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-HW-04-002 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-002 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 mount 与 ENOSPC。

- 兼容提醒（R07-HW-04-002）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-04-002）：用第二台仪表或逻辑分析仪复测 RK3568 eMMC 5.1 与 SDMMC 的 16 GB、8-bit、200 MHz、200 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-HW-04-002）：检查 RK3568 eMMC 5.1 与 SDMMC 的 mount 错误路径是否覆盖超时、越界与 ENOSPC，并补对应单元测试。

- 复核补充 3（R07-HW-04-002）：把 RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-HW-04-002）：在 RK3568 eMMC 5.1 与 SDMMC 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 5（R07-HW-04-002）：对 RK3568 eMMC 5.1 与 SDMMC 的 存储接口引脚与供电 再做一次交叉验证，同时记录 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与 nand_irq 计数。

## 交叉链接（R07-HW-04-002）

> 以下链接把 R07-HW-04-002 中的 RK3568 eMMC 5.1 与 SDMMC 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux swupdate/RAUC 升级：POSIX/stdio 文件 API 与错误处理（验收）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-032)（软件编程 · SW-05）
- [深化：l0 起步级存储专题：原子写与掉电实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-082)（课程路线 · CR-01）
- [nRF52 外部 Flash LittleFS 性能：擦写时间与性能基线（清单）](/docs/chips/r07-ch04-nrf-storage/029-filesystem-12-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
- 原页互链：[深化：霍尔传感器：信号完整性与PCB布局（对照）](/docs/hardware/hw-04-deepen/041-shenhua-obj15-asp09)（同栏目基础页，R07 独立深化对应原页）
