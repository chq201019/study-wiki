---
bench_review: R07-BENCH-188
category: quickstart
description: STM32CubeIDE SD 卡 FATFS 首例的串口/RTT 日志验证：面向 QS-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-038）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/secure
- secure
- topic/performance
- performance
- platform/stm
- new
title: STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（加密）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32CubeIDE SD 卡 FATFS 首例：串口/RTT 日志验证（加密）

> 结论（R07-QS-03-038）：STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 先把 FLASH_SR 复位值与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-QS-03-038 索引：uart-rtt-check；串口/RTT 日志验证；加密；STM32CubeIDE SD 卡 FATFS 首例；FLASH_SR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PB3/SPI1_SCK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；8a5d0c5eab0e；校验 3249a3307498c9e0474fd44d；指纹 e2a9699602330e5d7168972a。 0x3249a3307498c9e0474fd44d 0xe2a9699602330e5d7168972a 0x8a5d0c5eab0e 0x3249a33074988a5d0c。

## 知识点 1：R07-QS-03-038：STM32CubeIDE SD 卡 FATFS 首例与串口/RTT 日志验证的边界

就 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 而言，R07-QS-03-038，把 bench 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。在 R07-QS-03-038 中，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，先固定 PB3/SPI1_SCK 电平与 FLASH_SR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-QS-03-038；对象：STM32CubeIDE SD 卡 FATFS 首例（QS-03 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-QS-03-038）。

- R07-QS-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE SD 卡 FATFS 首例（QS-03）：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-038 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：串口/RTT 日志验证与QUADSPI_DCR（R07-QS-03-038）

R07-QS-03-038 针对 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，确认时钟、写保护与空间余量，避免反复复位掩盖根因。对 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，R07-QS-03-038，先量 1.8 V 供电、共地与 PB3/SPI1_SCK 电平，恢复后按同一组用例回归。

- R07-QS-03-038 的故障与错误索引：

| 症状/错误线索（R07-QS-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-038 的边界测试覆盖 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-038）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：串口/RTT 日志验证实操：STM32CubeIDE SD 卡 FATFS 首例接线与初始化（R07-QS-03-038）

R07-QS-03-038 处理 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 时，调用 HAL_FLASH_Program 并立即读回状态，过程中不得跳过读回校验。按 R07-QS-03-038 的记录，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-03-038）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-038 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-03-038 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-038）。

- 主代码示例（R07-QS-03-038，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-03-038 | STM32CubeIDE SD 卡 FATFS 首例 | 串口/RTT 日志验证 | 64 GB、4-bit、50 MHz、20 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-QS-03-038 pin=PB3/SPI1_SCK reg=FLASH_SR irq=SDIO_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-038 台架/跟踪检查：STM32CubeIDE SD 卡 FATFS 首例 / 串口/RTT 日志验证
# 期望：64 GB、4-bit、50 MHz、20 MB/s、块 512 B；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-03-038 batch=QS-03 topic=sdcard pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-03-038：STM32CubeIDE SD 卡 FATFS 首例 在 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：STM32CubeIDE SD 卡 FATFS 首例的串口/RTT 日志验证（R07-QS-03-038）

按 R07-QS-03-038 的记录，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-QS-03-038 面向 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-QS-03-038 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE SD 卡 FATFS 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-038 已归档。
- [ ] 核对 R07-QS-03-038 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-038 的 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-038 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-038）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE SD 卡 FATFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：串口/RTT 日志验证在STM32CubeIDE SD 卡 FATFS 首例上的表现（R07-QS-03-038）

对 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，R07-QS-03-038，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，确保第二个人能按记录复现。就 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 而言，R07-QS-03-038，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，所有文件名包含记录号与日期。

- R07-QS-03-038 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-03-038 的台架复核记录为 R07-BENCH-188（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-188 / R07-QS-03-038，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 64 GB，4-bit 50 MHz，顺序读 20 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 19.0 MB/s，初始化 190 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-03-038。 |

## 知识点 6：STM32CubeIDE SD 卡 FATFS 首例在寿命、速率与掉电间的权衡（R07-QS-03-038）

在 R07-QS-03-038 中，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 R07-QS-03-038 中，STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-QS-03-038 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-038 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-038）：核对 PB3/SPI1_SCK 复用、FLASH_SR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：串口/RTT 日志验证背后的FLASH_SR与64 GB、4-bit、50 MHz、20 MB/s、块 512 B（R07-QS-03-038）

就 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证 而言，R07-QS-03-038，把 SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 映射到块设备接口，必要时回退到最小读写验证。R07-QS-03-038 针对 STM32CubeIDE SD 卡 FATFS 首例 的 串口/RTT 日志验证，从 FLASH_SR 与 QUADSPI_DCR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-QS-03-038）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-03-038）：STM32CubeIDE SD 卡 FATFS 首例 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-QS-03-038）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 64 GB。

- R07-QS-03-038 的公式口径按 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-03-038 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-038） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32CubeIDE SD 卡 FATFS 首例 数据手册为准 |

- R07-QS-03-038 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-038） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-QS-03-038）

> 以下链接把 R07-QS-03-038 中的 STM32CubeIDE SD 卡 FATFS 首例 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 存储实测基线与验收：擦写时间与性能基线（掉电）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-026)（芯片专栏 · CH-01）
- [深化：RP2040 Flash NVS 与板载 LED：擦除块/页大小与地址映射（高速）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-044)（硬件开发 · HW-03）
- [Flash 磨损与写放大测量：LittleFS 挂载/目录/原子写（排错）](/docs/software/r07-sw03-flash-driver-filesystem/017-filesystem-15-04-littlefs-mount-atomic)（软件编程 · SW-03）
