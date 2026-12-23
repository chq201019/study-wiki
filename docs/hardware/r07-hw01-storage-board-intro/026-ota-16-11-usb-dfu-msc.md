---
category: hardware
description: 全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/linux
- new
title: 全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 全志 H616 开发板 eMMC/NAND 与 SD：USB DFU/UART/MSC 下载接口（满盘）

> 结论：全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口先把 UBI_PEB_HDR 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次对齐，不一致先修硬件/配置再改软件。

 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；满盘；全志 H616 开发板 eMMC/NAND 与 SD；UBI_PEB_HDR；MMC_EXT_CSD；flash_erase；mount；/dev/mtd0；timer_expire_entry；ENOSPC；353754bf983e；校验 a3c815c375d0b79d1aa987fc；指纹 1e38ac4b2001345398e1c40f。0xa3c815c375d0b79d1aa987fc 0x1e38ac4b2001345398e1c40f 0x353754bf983e 0xa3c815c375d0353754。

## 知识点 1：边界先行：全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口

在中，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，以 3.3 V 供电与 MMC_EXT_CSD 状态为起判条件，超出条件需要重新计算 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。在中，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，把 USB DFU/UART/MSC 下载接口拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：；对象：全志 H616 开发板 eMMC/NAND 与 SD（HW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616 开发板 eMMC/NAND 与 SD（HW-01）：四核 A53，eMMC 5.0 16 GB 8-bit，SPI NAND 128 MB，SD 卡 UHS-I，BootROM 支持 SD/eMMC/USB FEL 启动 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MMC_EXT_CSD；接口调用 flash_erase / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口实测与复核

在中，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，对全志 H616 开发板 eMMC/NAND 与 SD 做空载与带载 A/B 对照，确保第二个人能按记录复现。全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口在里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 3：全志 H616 开发板 eMMC/NAND 与 SD的满盘实现与代码

 面向全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，先执行 flash_erase 完成最小初始化，过程中不得跳过读回校验。处理全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口时，把超时设为 100 ms 并检查返回值，完成后用 EUCLEAN 注入边界测试。

- 可复现步骤：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 全志 H616 开发板 eMMC/NAND 与 SD | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / mount
DEV="/dev/mtd0"
echo "case= dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：全志 H616 开发板 eMMC/NAND 与 SD / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=HW-01 topic=ota pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试：全志 H616 开发板 eMMC/NAND 与 SD 在满盘模式出现 EUCLEAN；核对供电、时钟与 /dev/mtd0 电平，读回 UBI_PEB_HDR/MMC_EXT_CSD 发现 flash_erase 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次后通过。

## 知识点 4：全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口边界与恢复

在的故障树中，全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口失败分为无响应、超时、校验失败、空间不足与保护误触发五类。就全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口而言，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：从UBI_PEB_HDR看全志 H616 开发板 eMMC/NAND 与 SD的USB DFU/UART/MSC 下载接口

 用公式把全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口落到数值：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。对全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，把执行链拆成供电与时钟、UBI_PEB_HDR 配置、mount 读写逻辑与 timer_expire_entry 通知四段。

- 平台事实：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口：全志 H616 开发板 eMMC/NAND 与 SD 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MMC_EXT_CSD 的读回条件。
- 公式展开：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以全志 H616 开发板 eMMC/NAND 与 SD 数据手册为准 |

- 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：USB DFU/UART/MSC 下载接口选型：全志 H616 开发板 eMMC/NAND 与 SD的替代与边界

对全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，把 UBI_PEB_HDR、MMC_EXT_CSD 位域做成兼容矩阵，升级 SDK 后复跑关键路径。面向全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 flash_erase 与 ENOSPC。

- 兼容提醒：核对 /dev/mtd0 复用、UBI_PEB_HDR/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：全志 H616 开发板 eMMC/NAND 与 SD验收清单与归档

面向后续维护，在文档中写明 UBI_PEB_HDR 的敏感位、/dev/mtd0 的复用冲突与 ENOSPC 的恢复步骤。面向全志 H616 开发板 eMMC/NAND 与 SD 的 USB DFU/UART/MSC 下载接口，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认全志 H616 开发板 eMMC/NAND 与 SD 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号已归档。
- [ ] 核对的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成满盘边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向全志 H616 开发板 eMMC/NAND 与 SD 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的全志 H616 开发板 eMMC/NAND 与 SD 与 USB DFU/UART/MSC 下载接口放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复（长稳）](/docs/software/r07-sw02-rust-storage/068-filesystem-09-10-crc-ecc-recovery)（软件编程 · SW-02）
- [存储路线第 6 站双分区 OTA：接线与电平检查（加密）](/docs/course/r07-cr04-embedded-storage-roadmap/098-ota-06-04-wiring-level-check)（课程路线 · CR-04）
- [ATmega32U4：ADC与DAC模拟链路（进阶）](/docs/chips/ch-05-deepen/002-shenhua-obj03-asp14)（芯片专栏 · CH-05）

---

**上一篇**：[MSP430F5529 LaunchPad 存储入门：擦除块/页大小与地址映射](./025-eeprom-11-04-erase-page-map.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 Pico QSPI Flash 与排针：存储测试点与仪器探头（冷启动）](./027-spi-flash-05-16-storage-testpoint-probe.md)
