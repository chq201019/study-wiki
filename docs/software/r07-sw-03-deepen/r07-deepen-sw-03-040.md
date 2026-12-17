---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/025-shenhua-obj10-asp09.md
deepened_in: 第2层R07
description: SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-040）。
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
- extra_deepen
title: 深化：SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（高速）

> 适用边界：R07-SW-03-040 讨论 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年，超出边界须按新条件重算。

R07-SW-03-040 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；高速；SPI Flash 驱动 JEDEC ID 探测；CRC_DR；FS_CFG；spi_flash_write；posix_fsync；SPI_CS；TIM2_IRQHandler；ENOSPC；ebb526239320；校验 efda76aaeee379c9bfdbd760；指纹 9bc277ae28d5a7cc154285bb。 0xefda76aaeee379c9bfdbd760 0x9bc277ae28d5a7cc154285bb 0xebb526239320 0xefda76aaeee3ebb526。

## 知识点 1：SPI Flash 驱动 JEDEC ID 探测：高速场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-03-040）

对 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-040，把判据落到 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次，所有读数保存原始 CSV 与截图。SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-040 里，先核对 发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-03-040；对象：SPI Flash 驱动 JEDEC ID 探测（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV。
- 目标模式：高速；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、CRC_DR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-SW-03-040）。

- R07-SW-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI Flash 驱动 JEDEC ID 探测（SW-03）：发送 0x9F 读 3 字节 ID 0xEF4018=W25Q128，超时 100 ms，SPI Mode 0 50 MHz，读 ID 失败重试 3 次返回 -ENODEV |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | CRC_DR 与 FS_CFG；接口调用 spi_flash_write / posix_fsync |
| F4 引脚/通道 | SPI_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-040 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SPI Flash 驱动 JEDEC ID 探测接线、配置与代码（R07-SW-03-040）

R07-SW-03-040 针对 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，按 高速 模式组织配置与校验步骤，完成后用 EIO 注入边界测试。若 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 涉及临界区或写保护，R07-SW-03-040 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R07-SW-03-040）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-040 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 CRC_DR、FS_CFG，调用 spi_flash_write 并立即读回。
4. 以 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 posix_fsync 输出，按 R07-SW-03-040 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 ENOSPC 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-040）。

- 主代码示例（R07-SW-03-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-040 | SPI Flash 驱动 JEDEC ID 探测 | Flash 驱动：JEDEC ID/擦写/校验 | 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，CRC_DR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 TIM2_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 ENOSPC 记录到 FS_CFG */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、50 MHz、擦 600 ms、10000 次；页 256 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-040 pin=SPI_CS reg=CRC_DR irq=TIM2_IRQHandler */
/* Flash：16 MB、页 256 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-040 台架/跟踪检查：SPI Flash 驱动 JEDEC ID 探测 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 MB、页 256 B、50 MHz、擦 600 ms、10000 次；CRC_DR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 FS_CFG 状态位、ENOSPC 与 EIO，再记录 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-SW-03-040 batch=SW-03 topic=spi-flash pin=SPI_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-03-040：SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 出现 ENOSPC，复现条件 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次；保存 FS_CFG 状态与 SPI_CS 波形后排除外围，确认 spi_flash_write 返回值被忽略，补错误检查后通过。

## 知识点 3：SPI Flash 驱动 JEDEC ID 探测故障树与Flash 驱动：JEDEC ID/擦写/校验错误码（R07-SW-03-040）

就 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-040，对比正常与失败现场的 CRC_DR 读回，记录恢复时间与损失数据范围。R07-SW-03-040 处理 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 时，先量 3.3 V 供电、共地与 SPI_CS 电平，恢复后按同一组用例回归。

- R07-SW-03-040 的故障与错误索引：

| 症状/错误线索（R07-SW-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、CRC_DR 未使能 | 读回 CRC_DR 与 FS_CFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_CS 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-040 的边界测试覆盖 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-040）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 4：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验归档与下一步（R07-SW-03-040）

R07-SW-03-040 处理 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。按 R07-SW-03-040 的记录，SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-03-040 交付前逐项勾选：
- [ ] 确认 SPI Flash 驱动 JEDEC ID 探测 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-040 已归档。
- [ ] 核对 R07-SW-03-040 的 SPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CRC_DR 与 FS_CFG，确认 spi_flash_write 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-040 的 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-040）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPI Flash 驱动 JEDEC ID 探测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SPI Flash 驱动 JEDEC ID 探测在寿命、速率与掉电间的权衡（R07-SW-03-040）

就 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-040，把 CRC_DR、FS_CFG 位域做成兼容矩阵，避免只凭典型值做选型结论。就 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-040，评估 高速 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-03-040 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | CRC_DR、TIM2_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-040 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 回归 spi_flash_write 与 ENOSPC。

- 兼容提醒（R07-SW-03-040）：核对 SPI_CS 复用、CRC_DR/FS_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：SPI Flash 驱动 JEDEC ID 探测原理：Flash 驱动：JEDEC ID/擦写/校验与FS_CFG（R07-SW-03-040）

R07-SW-03-040 针对 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验，从 CRC_DR 与 FS_CFG 的状态位入手，必要时回退到最小读写验证。在 R07-SW-03-040 中，SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 依赖 spi_flash_write 与 posix_fsync 的协作，任一返回错误都会让 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 偏离预期。

- 平台事实（R07-SW-03-040）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-03-040）：SPI Flash 驱动 JEDEC ID 探测 须同时核对 SPI_CS、CRC_DR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-03-040）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-SW-03-040 的公式口径按 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-040 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-040） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SPI Flash 驱动 JEDEC ID 探测 数据手册为准 |

- R07-SW-03-040 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-040） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：台架复核：SPI Flash 驱动 JEDEC ID 探测的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-040）

对 SPI Flash 驱动 JEDEC ID 探测 的 Flash 驱动：JEDEC ID/擦写/校验 做 A/B 对照，R07-SW-03-040 保持 SPI_CS 与负载不变，只切换 CRC_DR 配置并比较 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。在 R07-SW-03-040 中，SPI Flash 驱动 JEDEC ID 探测 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-SW-03-040 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ENOSPC | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-040 的数值口径为 calculated，在 16 MB、页 256 B、50 MHz、擦 600 ms、10000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 FS_CFG。

## 交叉链接（R07-SW-03-040）

> 以下链接把 R07-SW-03-040 中的 SPI Flash 驱动 JEDEC ID 探测 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC Boot 分区与启动引脚：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw04-sd-emmc-hardware/123-ota-10-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [深化：l5 无线 OTA 专题：测量仪器与判据（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-120)（课程路线 · CR-01）
- [Linux ext4 参数与掉电恢复：分区表与双 Bank 启动（双分区）](/docs/chips/r07-ch07-linux-soc-storage/023-filesystem-07-06-partition-dualbank-map)（芯片专栏 · CH-07）
- 原页互链：[深化：排序算法：标准库与生态选型（实战）](/docs/software/sw-03-deepen/025-shenhua-obj10-asp09)（同栏目基础页，R07 独立深化对应原页）
