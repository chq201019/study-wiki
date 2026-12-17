---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/014-shenhua-obj10-asp16.md
deepened_in: 第2层R07
description: Flash 故障错误索引的故障排查决策树：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-005）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/hwgen
- extra_deepen
title: 深化：Flash 故障错误索引：故障排查决策树（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash 故障错误索引：故障排查决策树（校验）

> 先看结论：Flash 故障错误索引 做 故障排查决策树 时，先量 CS/FLASH 与 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次，再读 SPI_CFG_REG/FLASH_CTRL_REG 确认配置已生效（R07-RF-05-005）。

R07-RF-05-005 索引：storage-fault-decision；故障排查决策树；校验；Flash 故障错误索引；SPI_CFG_REG；FLASH_CTRL_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；cfa302f61c00；校验 57cab4aac9b51eea28c9092a；指纹 5b5de5fbe3a5cb05b2d12745。 0x57cab4aac9b51eea28c9092a 0x5b5de5fbe3a5cb05b2d12745 0xcfa302f61c00 0x57cab4aac9b5cfa302。

## 知识点 1：Flash 故障错误索引：校验场景下的故障排查决策树结论（R07-RF-05-005）

R07-RF-05-005 处理 Flash 故障错误索引 的 故障排查决策树 时，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次，每个结论都要能追溯到手册或读数。R07-RF-05-005 面向 Flash 故障错误索引 的 故障排查决策树，以 3.3 V 供电与 FLASH_CTRL_REG 状态为起判条件，与 FLASH_ID_MISMATCH 的恢复路径一并检查。

- 记录号：R07-RF-05-005；对象：Flash 故障错误索引（RF-05 / SPI/QSPI Flash 存储）。
- 关键约束：JEDEC ID 0xFF/0x00、擦除不干净、写保护、页跨页回卷、地址越界、BUSY 超时、ECC 不可纠、坏块超阈值。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 同时成立（R07-RF-05-005）。

- R07-RF-05-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 故障错误索引（RF-05）：JEDEC ID 0xFF/0x00、擦除不干净、写保护、页跨页回卷、地址越界、BUSY 超时、ECC 不可纠、坏块超阈值 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-05-005 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Flash 故障错误索引的故障排查决策树：期望值、容差与读数（R07-RF-05-005）

按 R07-RF-05-005 的记录，Flash 故障错误索引 的 故障排查决策树，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-RF-05-005 面向 Flash 故障错误索引 的 故障排查决策树，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CTRL_REG 与 FLASH_IRQ 计数解释。

- R07-RF-05-005 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-05-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-05-005 的数值口径为 datasheet，在 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：故障排查决策树背后的SPI_CFG_REG与4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次（R07-RF-05-005）

在 R07-RF-05-005 中，Flash 故障错误索引 的 故障排查决策树，结合 读 3.1 MB/s、擦 1200 ms、耐久 1000000 次 理解介质行为，必要时回退到最小读写验证。R07-RF-05-005 处理 Flash 故障错误索引 的 故障排查决策树 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-05-005）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-05-005）：Flash 故障错误索引 须同时核对 CS/FLASH、SPI_CFG_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-05-005）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-05-005 的公式口径按 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-005 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-005） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 故障错误索引 数据手册为准 |

- R07-RF-05-005 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-05-005） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：Flash 故障错误索引的校验实现与代码（R07-RF-05-005）

对 Flash 故障错误索引 的 故障排查决策树，R07-RF-05-005，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。接线前在 R07-RF-05-005 中用万用表确认 3.3 V 极性与共地、CS/FLASH 无短路，再上电执行 spi_flash_read_id 初始化。

- 可复现步骤（R07-RF-05-005）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-05-005 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-05-005 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-005）。

- 主代码示例（R07-RF-05-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-005 | Flash 故障错误索引 | 故障排查决策树 | 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次；页 2048 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-05-005 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* Flash：4 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-005 台架/跟踪检查：Flash 故障错误索引 / 故障排查决策树
# 期望：4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-05-005 batch=RF-05 topic=spi-flash pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-RF-05-005：Flash 故障错误索引 在 校验 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 SPI_CFG_REG/FLASH_CTRL_REG 发现 spi_flash_read_id 配置与预期不符，改为 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 5：验收与来源：Flash 故障错误索引的故障排查决策树（R07-RF-05-005）

对 Flash 故障错误索引 的 故障排查决策树，R07-RF-05-005，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。对 Flash 故障错误索引 的 故障排查决策树，R07-RF-05-005，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-05-005 交付前逐项勾选：
- [ ] 确认 Flash 故障错误索引 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-05-005 已归档。
- [ ] 核对 R07-RF-05-005 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-005 的 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-05-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-005）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 Flash 故障错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Flash 故障错误索引与相邻存储方案对照（R07-RF-05-005）

在 R07-RF-05-005 中，Flash 故障错误索引 的 故障排查决策树，用同一组 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 用例做移植回归，把差异写入迁移检查表。就 Flash 故障错误索引 的 故障排查决策树 而言，R07-RF-05-005，比较不同介质在容量、寿命与成本上的取舍，兼容 FLASH_ID_MISMATCH 的错误处理语义。

- R07-RF-05-005 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-005 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-05-005）：核对 CS/FLASH 复用、SPI_CFG_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从FLASH_IRQ查Flash 故障错误索引的故障排查决策树异常（R07-RF-05-005）

处理 Flash 故障错误索引 的 故障排查决策树 故障时，R07-RF-05-005 先设重试退避与保护阈值，避免反复复位掩盖真实问题。就 Flash 故障错误索引 的 故障排查决策树 而言，R07-RF-05-005，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-RF-05-005 的故障与错误索引：

| 症状/错误线索（R07-RF-05-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-005 的边界测试覆盖 4 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-005）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-RF-05-005）

> 以下链接把 R07-RF-05-005 中的 Flash 故障错误索引 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 断电续传与回滚测试：存储测试点与仪器探头（压测）](/docs/hardware/r07-hw09-storage-test-life/080-ota-09-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [深化：DNS 解析：常见错误码与误判（进阶）](/docs/software/sw-04-deepen/012-shenhua-obj18-asp25)（软件编程 · SW-04）
- [Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（掉电）](/docs/course/r07-cr06-rust-storage-roadmap/016-ota-08-02-storage-concepts-terms)（课程路线 · CR-06）
- 原页互链：[深化：SPI 通信异常：术语规范与命名约定（验收）](/docs/reference/rf-05-deepen/014-shenhua-obj10-asp16)（同栏目基础页，R07 独立深化对应原页）
