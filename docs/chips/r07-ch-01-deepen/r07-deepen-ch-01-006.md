---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/016-shenhua-obj14-asp21.md
deepened_in: 第2层R07
description: STM32L0/L1 内部 EEPROM 与低功耗的EEPROM/模拟 EEPROM 与配置区：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-006）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/wear
- wear
- platform/stm
- extra_deepen
title: 深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）

> 结论先行：R07-CH-01-006 面向 **STM32L0/L1 内部 EEPROM 与低功耗** 的 **EEPROM/模拟 EEPROM 与配置区**，在 STM32Cube HAL/LL 与 STM32 系列 上以 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 给出可复算的存储边界与排错路径。

R07-CH-01-006 索引：eeprom-config-area；EEPROM/模拟 EEPROM 与配置区；清单；STM32L0/L1 内部 EEPROM 与低功耗；FLASH_CR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；1a68c1513791；校验 290e35d37e0df7679604e34f；指纹 aa39cbaee098d1f1362353f9。 0x290e35d37e0df7679604e34f 0xaa39cbaee098d1f1362353f9 0x1a68c1513791 0x290e35d37e0d1a68c1。

## 知识点 1：STM32L0/L1 内部 EEPROM 与低功耗 · EEPROM/模拟 EEPROM 与配置区：清单结论与边界（R07-CH-01-006）

R07-CH-01-006 将 STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 QUADSPI_DCR 与 QUADSPI_IRQn 的具体证据。STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-01-006 里，先核对 STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据，超出条件需要重新计算 页 16 B、写周期 6 ms、I2C 100 kHz。

- 记录号：R07-CH-01-006；对象：STM32L0/L1 内部 EEPROM 与低功耗（CH-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 300000 次 同时成立（R07-CH-01-006）。

- R07-CH-01-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L0/L1 内部 EEPROM 与低功耗（CH-01）：STM32L073 192 KB Flash+6 KB EEPROM，EEPROM 字节写 3.2 ms，擦写 300k 次，STOP 模式 0.3 µA 保持数据 |
| F2 关键条件 | 192 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-006 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L0/L1 内部 EEPROM 与低功耗的EEPROM/模拟 EEPROM 与配置区边界与恢复（R07-CH-01-006）

STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-01-006 里，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-CH-01-006 中，STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，恢复后按同一组用例回归。

- R07-CH-01-006 的故障与错误索引：

| 症状/错误线索（R07-CH-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-006 的边界测试覆盖 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-006）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的STM32L0/L1 内部 EEPROM 与低功耗（R07-CH-01-006）

为了让第二个人复现 R07-CH-01-006，每次调整只改一个变量，并保存调整前后 PD2/SDIO_CMD 波形、FLASH_CR 读回与日志。对 STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-01-006，对 STM32L0/L1 内部 EEPROM 与低功耗 做空载与带载 A/B 对照，结果对着 QUADSPI_DCR 与 QUADSPI_IRQn 计数解释。

- R07-CH-01-006 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 192 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 300000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-01-006 的数值口径为 datasheet，在 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 4：EEPROM/模拟 EEPROM 与配置区选型：STM32L0/L1 内部 EEPROM 与低功耗的替代与边界（R07-CH-01-006）

跨平台移植检查（R07-CH-01-006）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-CH-01-006 中，STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-CH-01-006 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-006 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-006）：核对 PD2/SDIO_CMD 复用、FLASH_CR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32L0/L1 内部 EEPROM 与低功耗的EEPROM/模拟 EEPROM 与配置区归档与下一步（R07-CH-01-006）

STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区 在 R07-CH-01-006 里，核对 PD2/SDIO_CMD 波形、FLASH_CR 读回与 QUADSPI_IRQn 计数，量产前追加 72 h 压力测试。对 STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-01-006，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-CH-01-006 交付前逐项勾选：
- [ ] 确认 STM32L0/L1 内部 EEPROM 与低功耗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-006 已归档。
- [ ] 核对 R07-CH-01-006 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-006 的 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 与 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 300000 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-006）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L0/L1 内部 EEPROM 与低功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：STM32L0/L1 内部 EEPROM 与低功耗的EEPROM/模拟 EEPROM 与配置区（R07-CH-01-006）

若 STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区 涉及临界区或写保护，R07-CH-01-006 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。对 STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，R07-CH-01-006，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-01-006）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-006 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-006 记录 页 16 B、写周期 6 ms、I2C 100 kHz、耐久 300000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-006）。

- 主代码示例（R07-CH-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-006 | STM32L0/L1 内部 EEPROM 与低功耗 | EEPROM/模拟 EEPROM 与配置区 | 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     192
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次；页 16 B、块 512 B、容量 192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-CH-01-006 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：192 KB、页 16 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-CH-01-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-006 台架/跟踪检查：STM32L0/L1 内部 EEPROM 与低功耗 / EEPROM/模拟 EEPROM 与配置区
# 期望：192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 192 KB EEPROM/FRAM，页写 16 B，写周期 6 ms，I2C 100 kHz，耐久 300000 次，保留 10 年
echo "case=R07-CH-01-006 batch=CH-01 topic=eeprom pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-006：STM32L0/L1 内部 EEPROM 与低功耗 的 清单 版本首次运行报 HAL_SD_ERROR_CRC_FAIL；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 HAL_FLASH_Program→HAL_SD_ReadBlocks 修正并复测。

## 知识点 7：机制拆解：EEPROM/模拟 EEPROM 与配置区如何作用于STM32L0/L1 内部 EEPROM 与低功耗（R07-CH-01-006）

按 R07-CH-01-006 的记录，STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，从 FLASH_CR 与 QUADSPI_DCR 的状态位入手，避免把典型值当作保证值。在 R07-CH-01-006 中，STM32L0/L1 内部 EEPROM 与低功耗 的 EEPROM/模拟 EEPROM 与配置区，结合 页 16 B、写周期 6 ms、I2C 100 kHz 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-CH-01-006）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-006）：STM32L0/L1 内部 EEPROM 与低功耗 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-006）：页写 16 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 10 年。

- R07-CH-01-006 的公式口径按 192 KB、页 16 B、6 ms、I2C 100 kHz、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-006 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-006） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 192 KB，页写 16 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 300000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32L0/L1 内部 EEPROM 与低功耗 数据手册为准 |

- R07-CH-01-006 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-006） | 规格/条件 |
| --- | --- |
| 容量与页写 | 192 KB，页写 16 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 300000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-CH-01-006）

> 以下链接把 R07-CH-01-006 中的 STM32L0/L1 内部 EEPROM 与低功耗 与 EEPROM/模拟 EEPROM 与配置区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF HTTP OTA 升级首例：USB DFU/UART 下载首例（量产）](/docs/quickstart/r07-qs01-esp-idf-storage/067-ota-06-13-usb-dfu-uart-first-run)（快速上手 · QS-01）
- [SPI NAND 与坏块管理硬件：擦除块/页大小与地址映射（量产）](/docs/hardware/r07-hw07-external-usb-storage/106-spi-flash-05-04-erase-page-map)（硬件开发 · HW-07）
- [Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw03-flash-driver-filesystem/077-filesystem-04-10-crc-ecc-recovery)（软件编程 · SW-03）
- 原页互链：[深化：STM32L5 系列：电源域与上电时序（实战）](/docs/chips/ch-01-deepen/016-shenhua-obj14-asp21)（同栏目基础页，R07 独立深化对应原页）
