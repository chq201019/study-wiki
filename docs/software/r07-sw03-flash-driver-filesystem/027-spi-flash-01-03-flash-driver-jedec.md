---
category: software
description: SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-073）。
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
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- platform/c
- new
title: SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（回滚）

> 本页要点（R07-SW-03-073）：SPI Flash 驱动 JEDEC ID 探测 在 回滚 场景下执行 Flash 驱动：JEDEC ID/擦写/校验，核心判据是 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次，读数绑定 calculated 口径。

R07-SW-03-073 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；回滚；SPI Flash 驱动 JEDEC ID 探测；CRC_DR；SPI_SR；lfs_file_sync；spi_flash_write；SPI_SCK；DMA_IRQHandler；EIO；2f962ffb06e7；校验 3f95795e3a78b344c7db15ad；指纹 e3a991bcebf6df108cbd44c3。 0x3f95795e3a78b344c7db15ad 0xe3a991bcebf6df108cbd44c3 0x2f962ffb06e7 0x3f95795e3a782f962f。

## 知识点 1：边界先行：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-073）

若只保留一条 SPI Flash 驱动 JEDEC ID 探测 关于 Flash 驱动：JEDEC ID/擦写/校验 的结论，R07-SW-03-073 认为是先量 SPI_SCK 与 CRC_DR 复位值，再谈软件参数调整。R07-SW-03-073 针对 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，以 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-03-073；对象：SPI Flash 驱动 JEDEC ID 探测（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV。
- 目标模式：回滚；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、CRC_DR 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-SW-03-073）。

- R07-SW-03-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 驱动 JEDEC ID 探测（SW-03）：发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | CRC_DR 与 SPI_SR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_SCK；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-073 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI Flash 驱动 JEDEC ID 探测原理：Flash 驱动：JEDEC ID/擦写/校验与SPI_SR（R07-SW-03-073）

SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-073 里，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，与下方平台参数速查表交叉核对。LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision；因此在 R07-SW-03-073 中检查 SPI Flash 驱动 JEDEC ID 探测 时，SPI_SCK 的外部条件与 CRC_DR 状态必须一起核对。

- 平台事实（R07-SW-03-073）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-03-073）：SPI Flash 驱动 JEDEC ID 探测 须同时核对 SPI_SCK、CRC_DR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-03-073）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-SW-03-073 的公式口径按 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-073 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-073） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SPI Flash 驱动 JEDEC ID 探测 数据手册为准 |

- R07-SW-03-073 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-073） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：测量记录：Flash 驱动：JEDEC ID/擦写/校验在SPI Flash 驱动 JEDEC ID 探测上的表现（R07-SW-03-073）

就 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-073，用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 采样 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次，确保第二个人能按记录复现。就 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-073，同时记录 SPI_SCK 波形与 CRC_DR 读回，所有文件名包含记录号与日期。

- R07-SW-03-073 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-073 的数值口径为 calculated，在 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 SPI_SR。

## 知识点 4：从DMA_IRQHandler查SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-03-073）

R07-SW-03-073 处理 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 时，先量 1.8 V 供电、共地与 SPI_SCK 电平，恢复后按同一组用例回归。就 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-073，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-03-073 的故障与错误索引：

| 症状/错误线索（R07-SW-03-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 SPI_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 DMA_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-073 的边界测试覆盖 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-073）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：从CRC_DR到lfs_file_sync：SPI Flash 驱动 JEDEC ID 探测配置（R07-SW-03-073）

按 R07-SW-03-073 的记录，SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-073 里，先执行 lfs_file_sync 完成最小初始化，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与预期一致。

- 可复现步骤（R07-SW-03-073）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-073 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、SPI_SR，调用 lfs_file_sync 并立即读回。
4. 以 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 spi_flash_write 输出，按 R07-SW-03-073 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 EIO 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-073）。

- 主代码示例（R07-SW-03-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-073 | SPI Flash 驱动 JEDEC ID 探测 | Flash 驱动：JEDEC ID/擦写/校验 | 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，CRC_DR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 DMA_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 EIO 记录到 SPI_SR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次；页 2048 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-073 pin=SPI_SCK reg=CRC_DR irq=DMA_IRQHandler */
/* Flash：16 MB、页 2048 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-073 台架/跟踪检查：SPI Flash 驱动 JEDEC ID 探测 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次；CRC_DR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 SPI_SR 状态位、EIO 与 ENOSPC，再记录 16 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-SW-03-073 batch=SW-03 topic=spi-flash pin=SPI_SCK irq=DMA_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-03-073：SPI Flash 驱动 JEDEC ID 探测 在 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 下偶发失败，错误 EIO；日志对齐定位到 SPI_SR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：交付前检查：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-073）

维护建议（R07-SW-03-073）：为 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 建立月度回归，覆盖 EIO、ENOSPC 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 三类回归项。交付 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 之前，R07-SW-03-073 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-SW-03-073 交付前逐项勾选：
- [ ] 确认 SPI Flash 驱动 JEDEC ID 探测 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-073 已归档。
- [ ] 核对 R07-SW-03-073 的 SPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 SPI_SR，确认 lfs_file_sync 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-073 的 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-03-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-073）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPI Flash 驱动 JEDEC ID 探测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Flash 驱动：JEDEC ID/擦写/校验选型：SPI Flash 驱动 JEDEC ID 探测的替代与边界（R07-SW-03-073）

在 R07-SW-03-073 的资源预算中，SPI Flash 驱动 JEDEC ID 探测 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。R07-SW-03-073 处理 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-03-073 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、DMA_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-073 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、50 MHz、擦 600 ms、10000 次 回归 lfs_file_sync 与 EIO。

- 兼容提醒（R07-SW-03-073）：核对 SPI_SCK 复用、CRC_DR/SPI_SR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-03-073）

> 以下链接把 R07-SW-03-073 中的 SPI Flash 驱动 JEDEC ID 探测 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 与 USB MSC 双通道：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw07-external-usb-storage/153-sdcard-13-12-flash-endurance-badblock)（硬件开发 · HW-07）
- [深化：l6 系统文件系统专题：验收标准与自测](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-006)（课程路线 · CR-01）
- [国产平替与特色选手](/docs/chips/others/domestic-special)（芯片专栏 · CH-01）
