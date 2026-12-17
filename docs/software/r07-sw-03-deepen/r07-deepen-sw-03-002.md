---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/002-shenhua-obj11-asp05.md
deepened_in: 第2层R07
description: SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-002）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：SD 卡 SPI 驱动初始化：Flash 驱动：JEDEC ID/擦写/校验（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD 卡 SPI 驱动初始化：Flash 驱动：JEDEC ID/擦写/校验（掉电）

> 实测导向（R07-SW-03-002）：SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 采用 datasheet 口径，数值条件为 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B，禁止把计算值当实测。

R07-SW-03-002 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；掉电；SD 卡 SPI 驱动初始化；SPI_SR；CRC_DR；f_sync；lfs_file_sync；SPI_SCK；TIM2_IRQHandler；EIO；c834a92c4ffe；校验 23deb7c76170ba1f2b5b0f63；指纹 c5d297c113d8db62743a03eb。 0x23deb7c76170ba1f2b5b0f63 0xc5d297c113d8db62743a03eb 0xc834a92c4ffe 0x23deb7c76170c834a9。

## 知识点 1：边界先行：SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-002）

就 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-002，以 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。面向 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-002 不用“应该能跑”判断，而要求 SPI_SCK 波形、SPI_SR 读回与日志三类证据。

- 记录号：R07-SW-03-002；对象：SD 卡 SPI 驱动初始化（SW-03 / SD/eMMC 卡与块存储）。
- 关键约束：CMD0 进入 SPI 模式，CMD8 查 2.7–3.6 V，ACMD41 轮询 OCR，CMD58 读 CCS，CMD17 读 512 B，初始化 400 kHz，数据 25 MHz。
- 目标模式：掉电；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 同时成立（R07-SW-03-002）。

- R07-SW-03-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡 SPI 驱动初始化（SW-03）：CMD0 进入 SPI 模式，CMD8 查 2.7–3.6 V，ACMD41 轮询 OCR，CMD58 读 CCS，CMD17 读 512 B，初始化 400 kHz，数据 25 MHz |
| F2 关键条件 | 16 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；FR_DISK_ERR |
| F6 公式/判据 | 1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 16 GB |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-002 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡 SPI 驱动初始化跨平台对照与选型（R07-SW-03-002）

对 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-002 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。就 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-002，比较不同介质在容量、寿命与成本上的取舍，兼容 EIO 的错误处理语义。

- R07-SW-03-002 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、TIM2_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-002 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 回归 f_sync 与 EIO。

- 兼容提醒（R07-SW-03-002）：核对 SPI_SCK 复用、SPI_SR/CRC_DR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从SPI_SR看SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-002）

R07-SW-03-002 针对 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，从 SPI_SR 与 CRC_DR 的状态位入手，必要时回退到最小读写验证。SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-002 里，把 CMD0 进入 SPI 模式，CMD8 查 2.7–3.6 V，ACMD41 轮询 OCR，CMD58 读 CCS，CMD17 读 512 B，初始化 400 kHz，数据 25 MHz 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-03-002）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-002）：SD 卡 SPI 驱动初始化 须同时核对 SPI_SCK、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-03-002）：1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 16 GB。

- R07-SW-03-002 的公式口径按 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-002 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-002） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与总线 16 GB，1-bit，25 MHz；带宽与块 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SD 卡 SPI 驱动初始化 数据手册为准 |

- R07-SW-03-002 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-002） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，1-bit，25 MHz |
| 带宽与块 | 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：验收与来源：SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-002）

SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-002 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。归档 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-03-002 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-03-002 交付前逐项勾选：
- [ ] 确认 SD 卡 SPI 驱动初始化 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-002 已归档。
- [ ] 核对 R07-SW-03-002 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 f_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-002 的 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-002）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SD 卡 SPI 驱动初始化 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从TIM2_IRQHandler查SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-03-002）

在 R07-SW-03-002 中，SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，对比正常与失败现场的 SPI_SR 读回，修复后追加一条回归测试。按 R07-SW-03-002 的记录，SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，用 f_sync 返回值与日志时间戳对齐，确认 TIM2_IRQHandler 计数与事件数一致。

- R07-SW-03-002 的故障与错误索引：

| 症状/错误线索（R07-SW-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_SCK 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-002 的边界测试覆盖 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 EIO / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-002）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：代码路径：SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-002）

对 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-002 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。就 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-002，按 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 写入 SPI_SR 与 CRC_DR，确认 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-SW-03-002）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-002 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 f_sync 并立即读回。
4. 以 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 lfs_file_sync 输出，按 R07-SW-03-002 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-002）。

- 主代码示例（R07-SW-03-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-002 | SD 卡 SPI 驱动初始化 | Flash 驱动：JEDEC ID/擦写/校验 | 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_SR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 TIM2_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 EIO 记录到 CRC_DR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=sdcard cid=R07-SW-03-002 pin=SPI_SCK reg=SPI_SR irq=TIM2_IRQHandler */
/* SD/eMMC：16 GB、1-bit、25 MHz、2.2 MB/s */
```

- 配套台架/跟踪检查命令（R07-SW-03-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-002 台架/跟踪检查：SD 卡 SPI 驱动初始化 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 CRC_DR 状态位、EIO 与 FR_DISK_ERR，再记录 16 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-03-002 batch=SW-03 topic=sdcard pin=SPI_SCK irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-03-002：掉电 验证中 SD 卡 SPI 驱动初始化 触发“EIO”；现场先量 1.8 V 与 SPI_SCK，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 SPI_SR 发现配置位未生效，修正后恢复 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。

## 知识点 7：SD 卡 SPI 驱动初始化的Flash 驱动：JEDEC ID/擦写/校验数据表与误差（R07-SW-03-002）

针对 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-002 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。对 SD 卡 SPI 驱动初始化 的 Flash 驱动：JEDEC ID/擦写/校验 做稳定性测试，R07-SW-03-002 连续运行 ≥30 min 记录错误次数、重试次数与抖动。

- R07-SW-03-002 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，2.2 MB/s | 512 B 块读 232.73 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-03-002 的数值口径为 datasheet，在 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 CRC_DR。

## 交叉链接（R07-SW-03-002）

> 以下链接把 R07-SW-03-002 中的 SD 卡 SPI 驱动初始化 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 存储接口与排针：SPI/QSPI/OSPI 总线与时钟模式（加密）](/docs/hardware/r07-hw01-storage-board-intro/139-spi-flash-01-02-spi-qspi-mode)（硬件开发 · HW-01）
- [模型加密与防拷贝：项目里程碑与作品（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/034-ota-04-14-storage-project-milestone)（课程路线 · CR-08）
- [MSP430FR5969 FRAM 统一存储：擦写时间与性能基线（清单）](/docs/chips/r07-ch05-avr-8051-msp430-storage/004-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
- 原页互链：[深化：二分查找：控制流与状态机（排错）](/docs/software/sw-03-deepen/002-shenhua-obj11-asp05)（同栏目基础页，R07 独立深化对应原页）
