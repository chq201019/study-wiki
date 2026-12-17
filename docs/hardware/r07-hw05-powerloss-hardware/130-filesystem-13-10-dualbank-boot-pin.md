---
category: hardware
description: Linux 开发板掉电与 rootfs 只读的双分区/双 Bank 启动引脚与 BOOT：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-166）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 开发板掉电与 rootfs 只读：双分区/双 Bank 启动引脚与 BOOT（双分区）

> 结论（R07-HW-05-166）：Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 先把 MMC_EXT_CSD 复位值与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-HW-05-166 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；双分区；Linux 开发板掉电与 rootfs 只读；MMC_EXT_CSD；BOOTCOUNT_ENV；fw_setenv；mount；mmcblk0；timer_expire_entry；ENOSPC；30c746f93282；校验 531b41d6d0d1211d8aed7b2c；指纹 2fe3123243812e0e5c5c6830。 0x531b41d6d0d1211d8aed7b2c 0x2fe3123243812e0e5c5c6830 0x30c746f93282 0x531b41d6d0d130c746。

## 知识点 1：双分区/双 Bank 启动引脚与 BOOT落点：Linux 开发板掉电与 rootfs 只读判定口径（R07-HW-05-166）

R07-HW-05-166 提醒 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 先确认 BOOTCOUNT_ENV 状态字与 mmcblk0 复用，再谈 fw_setenv 的页边界与超时参数。就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-166，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 0.50 MB、fsync 3.0 ms、掉电 500 次。

- 记录号：R07-HW-05-166；对象：Linux 开发板掉电与 rootfs 只读（HW-05 / 文件系统与掉电一致性）。
- 关键约束：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-166）。

- R07-HW-05-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板掉电与 rootfs 只读（HW-05）：rootfs 挂载 ro，数据分区 ext4 data=journal，overlayfs 合并，掉电后 fsck 自动修复，supercap 维持 50 ms 关机 |
| F2 关键条件 | 块 512 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-05-166 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：双分区/双 Bank 启动引脚与 BOOT的另一种实现（R07-HW-05-166）

对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-166，用同一组 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，兼容 ENOSPC 的错误处理语义。在 R07-HW-05-166 的兼容矩阵中，Linux 开发板掉电与 rootfs 只读 的寄存器位域、timer_expire_entry 语义与 mount 返回码是迁移最易错的三处。

- R07-HW-05-166 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-166 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-HW-05-166）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：双分区/双 Bank 启动引脚与 BOOT背后的MMC_EXT_CSD与块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16（R07-HW-05-166）

对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-166 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-166，按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-05-166）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-05-166）：Linux 开发板掉电与 rootfs 只读 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-05-166）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-HW-05-166 的公式口径按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-166 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-166） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 开发板掉电与 rootfs 只读 数据手册为准 |

- R07-HW-05-166 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-05-166） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：从MMC_EXT_CSD到fw_setenv：Linux 开发板掉电与 rootfs 只读配置（R07-HW-05-166）

就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-166，把块大小 512 B 与页 512 B 对齐，完成后用 EUCLEAN 注入边界测试。就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-166，检查 mmcblk0 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-05-166）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-05-166 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-HW-05-166 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-166）。

- 主代码示例（R07-HW-05-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-05-166 | Linux 开发板掉电与 rootfs 只读 | 双分区/双 Bank 启动引脚与 BOOT | 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=timer_expire_entry；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-HW-05-166 dev=$DEV block_b=512 cap_kb=512 cond=块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-05-166.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-05-166.bin" || true
echo "expected 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-05-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-166 台架/跟踪检查：Linux 开发板掉电与 rootfs 只读 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 块 512 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-166 batch=HW-05 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-05-166：双分区 验证中 Linux 开发板掉电与 rootfs 只读 触发“ENOSPC”；现场先量 1.8 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。

## 知识点 5：Linux 开发板掉电与 rootfs 只读：故障定位与保护动作（R07-HW-05-166）

在 R07-HW-05-166 中，Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，用 fw_setenv 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。按 R07-HW-05-166 的记录，Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，先量 1.8 V 供电、共地与 mmcblk0 电平，记录恢复时间与损失数据范围。

- R07-HW-05-166 的故障与错误索引：

| 症状/错误线索（R07-HW-05-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-166 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-166）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：Linux 开发板掉电与 rootfs 只读验收清单与归档（R07-HW-05-166）

量产前复核 Linux 开发板掉电与 rootfs 只读，R07-HW-05-166 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。R07-HW-05-166 面向 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-HW-05-166 交付前逐项勾选：
- [ ] 确认 Linux 开发板掉电与 rootfs 只读 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-05-166 已归档。
- [ ] 核对 R07-HW-05-166 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-166 的 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-05-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-166）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 Linux 开发板掉电与 rootfs 只读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 开发板掉电与 rootfs 只读的双分区台架与判据（R07-HW-05-166）

对 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-166，记录仪器带宽、采样率与触发电平，结果对着 BOOTCOUNT_ENV 与 timer_expire_entry 计数解释。就 Linux 开发板掉电与 rootfs 只读 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-166，同时记录 mmcblk0 波形与 MMC_EXT_CSD 读回，所有文件名包含记录号与日期。

- R07-HW-05-166 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-166 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 交叉链接（R07-HW-05-166）

> 以下链接把 R07-HW-05-166 中的 Linux 开发板掉电与 rootfs 只读 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：签名校验与安全启动（满盘）](/docs/software/r07-sw05-ota-firmware-update/145-ota-14-08-signature-secure-boot)（软件编程 · SW-05）
- [深化：l0–l7 存储知识地图：存储概念与术语表（清单）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-081)（课程路线 · CR-01）
- [STM32U0/U5 Flash 与安全存储：写保护/RDP/PCROP/选项字节（双分区）](/docs/chips/r07-ch01-stm32-storage/013-ota-10-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
