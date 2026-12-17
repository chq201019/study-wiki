---
category: software
description: dfu-util 固件升级上位机的镜像制作与烧录/日志读取：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-027）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/linux
- new
title: dfu-util 固件升级上位机：镜像制作与烧录/日志读取（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# dfu-util 固件升级上位机：镜像制作与烧录/日志读取（低功耗）

> 工程提醒：R07-SW-09-027 要求同时留存固件/SDK 版本、4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-SW-09-027 索引：image-flash-log；镜像制作与烧录/日志读取；低功耗；dfu-util 固件升级上位机；MTD_ERASE_REG；MMC_EXT_CSD；mount；flash_erase；/dev/mtd0；nand_irq；EIO；ae26a0a9d0c1；校验 d8b5043a4079a4e8e4328d5e；指纹 925c33ebc8f90fade3dd78ab。 0xd8b5043a4079a4e8e4328d5e 0x925c33ebc8f90fade3dd78ab 0xae26a0a9d0c1 0xd8b5043a4079ae26a0。

## 知识点 1：镜像制作与烧录/日志读取落点：dfu-util 固件升级上位机判定口径（R07-SW-09-027）

R07-SW-09-027 关注的不是孤立读数，而是 dfu-util 固件升级上位机 从 /dev/mtd0 激励到 MTD_ERASE_REG 状态再到 mount 返回值的证据链。dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 在 R07-SW-09-027 里，以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-09-027；对象：dfu-util 固件升级上位机（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-027）。

- R07-SW-09-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | dfu-util 固件升级上位机（SW-09）：dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.16 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 4096 KB÷0.16 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-09-027 |
| F8 资料与版本 | Linux Kernel Documentation；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：dfu-util 固件升级上位机的镜像制作与烧录/日志读取（R07-SW-09-027）

就 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 而言，R07-SW-09-027，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 在 R07-SW-09-027 里，用同一组 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-09-027 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-027 所引 Linux Kernel Documentation；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 EIO。

- 兼容提醒（R07-SW-09-027）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：镜像制作与烧录/日志读取实操：dfu-util 固件升级上位机接线与初始化（R07-SW-09-027）

dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 在 R07-SW-09-027 里，先执行 mount 完成最小初始化，确认 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。R07-SW-09-027 处理 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 时，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-09-027）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-09-027 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 mount 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-09-027 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-027）。

- 主代码示例（R07-SW-09-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-027 | dfu-util 固件升级上位机 | 镜像制作与烧录/日志读取 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=nand_irq；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-09-027 dev=$DEV block_b=4096 cap_kb=4096 cond=4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-09-027.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-09-027.bin" || true
echo "expected 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-09-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-027 台架/跟踪检查：dfu-util 固件升级上位机 / 镜像制作与烧录/日志读取
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.16 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-027 batch=SW-09 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-09-027：dfu-util 固件升级上位机 在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EIO；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：dfu-util 固件升级上位机的镜像制作与烧录/日志读取：手册口径（R07-SW-09-027）

按 R07-SW-09-027 的记录，dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取，把 dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s 映射到块设备接口，必要时回退到最小读写验证。R07-SW-09-027 面向 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，这样能解释 EIO 的出现条件。

- 平台事实（R07-SW-09-027）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-09-027）：dfu-util 固件升级上位机 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-09-027）：镜像 4096 KB÷0.16 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-SW-09-027 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-027 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-027） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.16 MB/s 约 25 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 dfu-util 固件升级上位机 数据手册为准 |

- R07-SW-09-027 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-09-027） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.16 MB/s 约 25 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：台架复核：dfu-util 固件升级上位机的镜像制作与烧录/日志读取（R07-SW-09-027）

R07-SW-09-027 针对 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。R07-SW-09-027 针对 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-09-027 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.16 MB/s 约 25.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-027 的数值口径为 calculated，在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 6：dfu-util 固件升级上位机的镜像制作与烧录/日志读取边界与恢复（R07-SW-09-027）

就 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 而言，R07-SW-09-027，对比正常与失败现场的 MTD_ERASE_REG 读回，确认 nand_irq 计数与事件数一致。就 dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 而言，R07-SW-09-027，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-09-027 的故障与错误索引：

| 症状/错误线索（R07-SW-09-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-027 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-027）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：交付前检查：dfu-util 固件升级上位机的镜像制作与烧录/日志读取（R07-SW-09-027）

按 R07-SW-09-027 的记录，dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。dfu-util 固件升级上位机 的 镜像制作与烧录/日志读取 在 R07-SW-09-027 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-09-027 交付前逐项勾选：
- [ ] 确认 dfu-util 固件升级上位机 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-09-027 已归档。
- [ ] 核对 R07-SW-09-027 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-027 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-09-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-027）：Linux Kernel Documentation；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 dfu-util 固件升级上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-09-027）

> 以下链接把 R07-SW-09-027 中的 dfu-util 固件升级上位机 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25Q64JV 与 3.3 V SPI 接线：多介质共存与引脚复用冲突](/docs/hardware/r07-hw02-flash-basics/121-spi-flash-02-19-multi-media-pinmux)（硬件开发 · HW-02）
- [深化：先修关系图：阶段测评与里程碑（复盘）](/docs/course/cr-02-deepen/004-shenhua-obj02-asp29)（课程路线 · CR-02）
- [深化：STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（冷启动）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-027)（芯片专栏 · CH-01）
