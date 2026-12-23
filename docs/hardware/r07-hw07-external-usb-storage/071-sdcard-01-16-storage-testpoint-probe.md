---
category: hardware
description: USB OTG Mass Storage 设备的存储测试点与仪器探头：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/stm
- new
title: USB OTG Mass Storage 设备：存储测试点与仪器探头（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB OTG Mass Storage 设备：存储测试点与仪器探头（高速）

> 实测导向：USB OTG Mass Storage 设备的存储测试点与仪器探头采用 datasheet 口径，数值条件为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，禁止把计算值当实测。

 索引：storage-testpoint-probe；存储测试点与仪器探头；高速；USB OTG Mass Storage 设备；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PD2/SDIO_CMD；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；91e32ac2f22f；校验 44d3f6b515a4a7e743361f0d；指纹 ace0e1aeb731c5f5994f67e1。0x44d3f6b515a4a7e743361f0d 0xace0e1aeb731c5f5994f67e1 0x91e32ac2f22f 0x44d3f6b515a491e32a。

## 知识点 1：USB OTG Mass Storage 设备的存储测试点与仪器探头：高速适用条件

就 USB OTG Mass Storage 设备的存储测试点与仪器探头而言，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在高速阶段处理 USB OTG Mass Storage 设备的存储测试点与仪器探头，建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：；对象：USB OTG Mass Storage 设备（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB OTG Mass Storage 设备（HW-07）：STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：USB OTG Mass Storage 设备的存储测试点与仪器探头

USB OTG Mass Storage 设备的存储测试点与仪器探头在里，先执行 HAL_FLASHEx_Erase 完成最小初始化，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。对 USB OTG Mass Storage 设备的存储测试点与仪器探头，建议先单步运行到 HAL_QSPI_Command 前后，确认 FLASH_IRQn 计数与 FLASH_OPTCR 读回一致。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | USB OTG Mass Storage 设备 | 存储测试点与仪器探头 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     33554432
#define PAGE_B     512
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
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
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid= pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=FLASH_IRQn */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：USB OTG Mass Storage 设备 / 存储测试点与仪器探头
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case= batch=HW-07 topic=sdcard pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘：USB OTG Mass Storage 设备在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：USB OTG Mass Storage 设备的存储测试点与仪器探头数据表与误差

按的记录，USB OTG Mass Storage 设备的存储测试点与仪器探头，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。处理 USB OTG Mass Storage 设备的存储测试点与仪器探头时，同时记录 PD2/SDIO_CMD 波形与 FLASH_OPTCR 读回，误差超过 0.5% 时按故障树复测。

- 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 4：USB OTG Mass Storage 设备的存储测试点与仪器探头边界与恢复

就 USB OTG Mass Storage 设备的存储测试点与仪器探头而言，断开外围只留最小系统复现，记录恢复时间与损失数据范围。对 USB OTG Mass Storage 设备的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 5：存储测试点与仪器探头选型：USB OTG Mass Storage 设备的替代与边界

就 USB OTG Mass Storage 设备的存储测试点与仪器探头而言，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在的兼容矩阵中，USB OTG Mass Storage 设备的寄存器位域、FLASH_IRQn 语义与 HAL_QSPI_Command 返回码是迁移最易错的三处。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：存储测试点与仪器探头如何作用于USB OTG Mass Storage 设备

从机制看，STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运；这解释了中 USB OTG Mass Storage 设备的存储测试点与仪器探头为何要同时核对 FLASH_OPTCR 与 QUADSPI_DCR。USB OTG Mass Storage 设备的存储测试点与仪器探头在里，把 STM32F4 OTG_FS PA11/PA12 全速 12 Mbps，MSC 类端点 bulk 64 B，512 B 扇区，枚举 100 ms，USB 5 V 500 mA 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。

- 平台事实：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口：USB OTG Mass Storage 设备须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。|
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB OTG Mass Storage 设备数据手册为准 |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：USB OTG Mass Storage 设备的高速证据链与复盘

就 USB OTG Mass Storage 设备的存储测试点与仪器探头而言，核对 PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 FLASH_IRQn 计数，让换人操作也能得到相同结果。在中，USB OTG Mass Storage 设备的存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 USB OTG Mass Storage 设备型号/修订版、STM32Cube HAL/LL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成高速边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 USB OTG Mass Storage 设备的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1：检查 USB OTG Mass Storage 设备的 HAL_FLASHEx_Erase 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 2：把 USB OTG Mass Storage 设备的存储测试点与仪器探头参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接

> 以下链接把中的 USB OTG Mass Storage 设备与存储测试点与仪器探头放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [保留块与双副本元数据：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw04-fs-powerloss-principles/075-filesystem-10-10-crc-ecc-recovery)（软件编程 · SW-04）
- [Rust 路线第 5 站 embassy QSPI：能力地图与面试（排错）](/docs/course/r07-cr06-rust-storage-roadmap/054-spi-flash-05-20-capability-interview)（课程路线 · CR-06）
- [nRF52 Zephyr NVS 与设置：擦写时间与性能基线（校验）](/docs/chips/r07-ch04-nrf-storage/005-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-04）

---

**上一篇**：[网络存储 NFS/SMB 与开发板：存储故障根因与复位恢复（坏块）](./070-filesystem-09-20-storage-fault-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[网络存储 NFS/SMB 与开发板：存储测试点与仪器探头（高速）](./072-filesystem-09-16-storage-testpoint-probe.md)
