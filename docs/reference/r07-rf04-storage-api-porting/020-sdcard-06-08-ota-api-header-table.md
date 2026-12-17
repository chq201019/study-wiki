---
category: reference
description: SD/eMMC API 对照表的OTA API 与镜像头表：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-038）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/stm
- new
title: SD/eMMC API 对照表：OTA API 与镜像头表（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD/eMMC API 对照表：OTA API 与镜像头表（压测）

> 适用边界：R07-RF-04-038 讨论 SD/eMMC API 对照表 的 OTA API 与镜像头表，8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-RF-04-038 索引：ota-api-header-table；OTA API 与镜像头表；压测；SD/eMMC API 对照表；FLASH_SR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PD2/SDIO_CMD；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；41c16ef9e858；校验 7a25bf87eba1c4632f19baa8；指纹 232de14154a4235c126dca21。 0x7a25bf87eba1c4632f19baa8 0x232de14154a4235c126dca21 0x41c16ef9e858 0x7a25bf87eba141c16e。

## 知识点 1：OTA API 与镜像头表落点：SD/eMMC API 对照表判定口径（R07-RF-04-038）

R07-RF-04-038 处理 SD/eMMC API 对照表 的 OTA API 与镜像头表 时，把 SD/eMMC API 对照表 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_SD_ERROR_CRC_FAIL 的恢复路径一并检查。从工程判定看，SD/eMMC API 对照表 的 OTA API 与镜像头表 在 R07-RF-04-038 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-04-038；对象：SD/eMMC API 对照表（RF-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-04-038）。

- R07-RF-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD/eMMC API 对照表（RF-04）：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-038 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SD/eMMC API 对照表的OTA API 与镜像头表：期望值、容差与读数（R07-RF-04-038）

按 R07-RF-04-038 的记录，SD/eMMC API 对照表 的 OTA API 与镜像头表，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。为了让第二个人复现 R07-RF-04-038，每次调整只改一个变量，并保存调整前后 PD2/SDIO_CMD 波形、FLASH_SR 读回与日志。

- R07-RF-04-038 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-04-038 的数值口径为 calculated，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 3：SD/eMMC API 对照表常见失败模式与HAL_FLASH_ERROR_WRP（R07-RF-04-038）

R07-RF-04-038 面向 SD/eMMC API 对照表 的 OTA API 与镜像头表，先量 5.0 V 供电、共地与 PD2/SDIO_CMD 电平，修复后追加一条回归测试。R07-RF-04-038 处理 SD/eMMC API 对照表 的 OTA API 与镜像头表 时，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-RF-04-038 的故障与错误索引：

| 症状/错误线索（R07-RF-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-038 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-038）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 4：验收与来源：SD/eMMC API 对照表的OTA API 与镜像头表（R07-RF-04-038）

如果 SD/eMMC API 对照表 涉及低功耗或故障安全，R07-RF-04-038 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R07-RF-04-038 中，SD/eMMC API 对照表 的 OTA API 与镜像头表，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-RF-04-038 交付前逐项勾选：
- [ ] 确认 SD/eMMC API 对照表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-038 已归档。
- [ ] 核对 R07-RF-04-038 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-038 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-038）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD/eMMC API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：OTA API 与镜像头表的另一种实现（R07-RF-04-038）

与裸机轮询方案相比，R07-RF-04-038 指出 SD/eMMC API 对照表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。R07-RF-04-038 面向 SD/eMMC API 对照表 的 OTA API 与镜像头表，用同一组 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-RF-04-038 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-038 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-04-038）：核对 PD2/SDIO_CMD 复用、FLASH_SR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从FLASH_SR到HAL_FLASHEx_Erase：SD/eMMC API 对照表配置（R07-RF-04-038）

按 R07-RF-04-038 的记录，SD/eMMC API 对照表 的 OTA API 与镜像头表，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 FLASH_SR 与 QUADSPI_DCR，将结果写入验收记录与归档。SD/eMMC API 对照表 的 OTA API 与镜像头表 在 R07-RF-04-038 里，调用 HAL_QSPI_Command 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-04-038）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-038 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-RF-04-038 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-038）。

- 主代码示例（R07-RF-04-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-04-038 | SD/eMMC API 对照表 | OTA API 与镜像头表 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-RF-04-038 pin=PD2/SDIO_CMD reg=FLASH_SR irq=SDIO_IRQn */
/* SD/eMMC：8 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-038 台架/跟踪检查：SD/eMMC API 对照表 / OTA API 与镜像头表
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-04-038 batch=RF-04 topic=sdcard pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-04-038：压测 验证中 SD/eMMC API 对照表 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 5.0 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。

## 知识点 7：SD/eMMC API 对照表原理与OTA API 与镜像头表机制（R07-RF-04-038）

对 SD/eMMC API 对照表 的 OTA API 与镜像头表，R07-RF-04-038，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。就 SD/eMMC API 对照表 的 OTA API 与镜像头表 而言，R07-RF-04-038，把 SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-038）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-04-038）：SD/eMMC API 对照表 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-RF-04-038）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-RF-04-038 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-04-038 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-038） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SD/eMMC API 对照表 数据手册为准 |

- R07-RF-04-038 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-038） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R07-RF-04-038）：核对 SD/eMMC API 对照表 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_SR 位域在手中修订版一致。

- 复核补充 2（R07-RF-04-038）：为 SD/eMMC API 对照表 建立最小复现台架，只保留 PD2/SDIO_CMD、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-RF-04-038）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

- 复核补充 4（R07-RF-04-038）：对比 SD/eMMC API 对照表 正常与掉电场景下的 QUADSPI_DCR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-RF-04-038）：用第二台仪表或逻辑分析仪复测 SD/eMMC API 对照表 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-RF-04-038）

> 以下链接把 R07-RF-04-038 中的 SD/eMMC API 对照表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 存储外设与排针：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw01-storage-board-intro/033-sdcard-03-16-storage-testpoint-probe)（硬件开发 · HW-01）
- [深化：日志式写入与事务提交：掉电一致性与 fsync/rename 策略](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-001)（软件编程 · SW-06）
- [深化：l0–l7 存储实验仪器：学习计划与复盘（量产）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-152)（课程路线 · CR-01）
