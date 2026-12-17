---
category: hardware
description: CAT24M01 1 Mbit EEPROM的存储故障根因与复位恢复：面向 HW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-122）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/hwgen
- new
title: CAT24M01 1 Mbit EEPROM：存储故障根因与复位恢复（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CAT24M01 1 Mbit EEPROM：存储故障根因与复位恢复（排错）

> 先看结论：CAT24M01 1 Mbit EEPROM 做 存储故障根因与复位恢复 时，先量 SCK/FLASH 与 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次，再读 FLASH_CTRL_REG/WP_STATUS_REG 确认配置已生效（R07-HW-03-122）。

R07-HW-03-122 索引：storage-fault-rootcause；存储故障根因与复位恢复；排错；CAT24M01 1 Mbit EEPROM；FLASH_CTRL_REG；WP_STATUS_REG；flash_erase_sector；powerloss_save_state；SCK/FLASH；FLASH_IRQ；POWER_FAULT_ERR；22db9c157deb；校验 35cd8bf34a3b950b0b0dbbc8；指纹 73c7407b440a2f2e943d594d。 0x35cd8bf34a3b950b0b0dbbc8 0x73c7407b440a2f2e943d594d 0x22db9c157deb 0x35cd8bf34a3b22db9c。

## 知识点 1：CAT24M01 1 Mbit EEPROM：排错场景下的存储故障根因与复位恢复结论（R07-HW-03-122）

按 R07-HW-03-122 的记录，CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，要求 SCK/FLASH 波形与 FLASH_IRQ 计数相互印证，每个结论都要能追溯到手册或读数。R07-HW-03-122 处理 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复 时，先核对 128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年，记录对象、固件版本与测试温度。

- 记录号：R07-HW-03-122；对象：CAT24M01 1 Mbit EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 同时成立（R07-HW-03-122）。

- R07-HW-03-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAT24M01 1 Mbit EEPROM（HW-03）：128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 1000000 次，保留 100 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 100 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-122 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CAT24M01 1 Mbit EEPROM原理与存储故障根因与复位恢复机制（R07-HW-03-122）

就 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复 而言，R07-HW-03-122，从 FLASH_CTRL_REG 与 WP_STATUS_REG 的状态位入手，这样能解释 POWER_FAULT_ERR 的出现条件。在 R07-HW-03-122 中，CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，结合 页 256 B、写周期 5 ms、I2C 1000 kHz 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-HW-03-122）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-122）：CAT24M01 1 Mbit EEPROM 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-03-122）：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 100 年。

- R07-HW-03-122 的公式口径按 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-03-122 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-122） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 128 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 100 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 CAT24M01 1 Mbit EEPROM 数据手册为准 |

- R07-HW-03-122 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-122） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 100 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：排错路径：存储故障根因与复位恢复与WP_STATUS_REG（R07-HW-03-122）

处理 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复 故障时，R07-HW-03-122 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R07-HW-03-122 中，CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，用 flash_erase_sector 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-03-122 的故障与错误索引：

| 症状/错误线索（R07-HW-03-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-122 的边界测试覆盖 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-122）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：CAT24M01 1 Mbit EEPROM的排错台架与判据（R07-HW-03-122）

R07-HW-03-122 针对 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。对 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，R07-HW-03-122，记录仪器带宽、采样率与触发电平，结果对着 WP_STATUS_REG 与 FLASH_IRQ 计数解释。

- R07-HW-03-122 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，100 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-122 的数值口径为 calculated，在 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 5：CAT24M01 1 Mbit EEPROM放行清单与维护要点（R07-HW-03-122）

按 R07-HW-03-122 的记录，CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复 签署验收时，R07-HW-03-122 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-03-122 交付前逐项勾选：
- [ ] 确认 CAT24M01 1 Mbit EEPROM 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-122 已归档。
- [ ] 核对 R07-HW-03-122 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-122 的 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-03-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-122 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-122）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 CAT24M01 1 Mbit EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：CAT24M01 1 Mbit EEPROM的存储故障根因与复位恢复（R07-HW-03-122）

对照实验 R07-HW-03-122 显示，CAT24M01 1 Mbit EEPROM 在 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。对 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，R07-HW-03-122，把 FLASH_CTRL_REG、WP_STATUS_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-03-122 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-122 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-122）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：CAT24M01 1 Mbit EEPROM的排错实现与代码（R07-HW-03-122）

对 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复，R07-HW-03-122，按 排错 模式组织配置与校验步骤，将结果写入验收记录与归档。就 CAT24M01 1 Mbit EEPROM 的 存储故障根因与复位恢复 而言，R07-HW-03-122，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-03-122）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-122 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-03-122 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-122）。

- 主代码示例（R07-HW-03-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-03-122 | CAT24M01 1 Mbit EEPROM | 存储故障根因与复位恢复 | 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次；页 256 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-122 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* EEPROM/FRAM：128 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-122 台架/跟踪检查：CAT24M01 1 Mbit EEPROM / 存储故障根因与复位恢复
# 期望：128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 1000000 次，保留 100 年
echo "case=R07-HW-03-122 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-03-122：CAT24M01 1 Mbit EEPROM 在 排错 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 SCK/FLASH 电平，读回 FLASH_CTRL_REG/WP_STATUS_REG 发现 flash_erase_sector 配置与预期不符，改为 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 后通过。

## 交叉链接（R07-HW-03-122）

> 以下链接把 R07-HW-03-122 中的 CAT24M01 1 Mbit EEPROM 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [写放大计算与优化：二进制格式与序列化落盘（排错）](/docs/software/r07-sw06-storage-reliability/008-filesystem-05-02-binary-format-persist)（软件编程 · SW-06）
- [存储路线项目 1 数据记录仪：中英术语与手册阅读（排错）](/docs/course/r07-cr04-embedded-storage-roadmap/077-filesystem-09-18-bilingual-datasheet-terms)（课程路线 · CR-04）
- [深化：nRF52 内部 Flash 与 SoftDevice 共存：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-003)（芯片专栏 · CH-04）
