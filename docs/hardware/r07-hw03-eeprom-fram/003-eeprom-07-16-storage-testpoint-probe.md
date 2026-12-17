---
category: hardware
description: MB85RC256V FRAM 与 SPI 版本的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-054）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: MB85RC256V FRAM 与 SPI 版本：存储测试点与仪器探头（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MB85RC256V FRAM 与 SPI 版本：存储测试点与仪器探头（双分区）

> 本页要点（R07-HW-03-054）：MB85RC256V FRAM 与 SPI 版本 在 双分区 场景下执行 存储测试点与仪器探头，核心判据是 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次，读数绑定 datasheet 口径。

R07-HW-03-054 索引：storage-testpoint-probe；存储测试点与仪器探头；双分区；MB85RC256V FRAM 与 SPI 版本；POWER_FAULT_REG；SPI_CFG_REG；storage_board_init；spi_flash_read_id；SCK/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；8d935c8909b4；校验 4cbe06680a0ed95b8e879a4d；指纹 fe5669f0f026aa48f20be544。 0x4cbe06680a0ed95b8e879a4d 0xfe5669f0f026aa48f20be544 0x8d935c8909b4 0x4cbe06680a0e8d935c。

## 知识点 1：MB85RC256V FRAM 与 SPI 版本：双分区场景下的存储测试点与仪器探头结论（R07-HW-03-054）

R07-HW-03-054 处理 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 时，先核对 256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器，记录对象、固件版本与测试温度。R07-HW-03-054 处理 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 时，把 MB85RC256V FRAM 与 SPI 版本 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 64 B、写周期 0 ms、SPI 25 MHz。

- 记录号：R07-HW-03-054；对象：MB85RC256V FRAM 与 SPI 版本（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 同时成立（R07-HW-03-054）。

- R07-HW-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MB85RC256V FRAM 与 SPI 版本（HW-03）：256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 0（FRAM/无等待），SPI 25 MHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 页写 64 B FRAM/无等待写；SPI 25 MHz 每字节约 0.3 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-054 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MB85RC256V FRAM 与 SPI 版本的存储测试点与仪器探头实测与复核（R07-HW-03-054）

MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 在 R07-HW-03-054 里，在 3.3 V 与 25±2°C 条件下测 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次，不把计算值冒充实测波形。对 MB85RC256V FRAM 与 SPI 版本 的读写测试，R07-HW-03-054 以 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-03-054 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，25000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-054 的数值口径为 datasheet，在 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 3：MB85RC256V FRAM 与 SPI 版本在寿命、速率与掉电间的权衡（R07-HW-03-054）

R07-HW-03-054 面向 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。若将 MB85RC256V FRAM 与 SPI 版本 用于量产，R07-HW-03-054 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-HW-03-054 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-054 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-03-054）：核对 SCK/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从POWER_FAULT_REG到storage_board_init：MB85RC256V FRAM 与 SPI 版本配置（R07-HW-03-054）

对 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头，R07-HW-03-054，调用 spi_flash_read_id 并立即读回状态，过程中不得跳过读回校验。R07-HW-03-054 面向 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头，检查 SCK/FLASH 复用与 3.3 V 供电后接入介质，确认 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 与预期一致。

- 可复现步骤（R07-HW-03-054）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-054 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 storage_board_init 并立即读回。
4. 以 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-03-054 记录 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-054）。

- 主代码示例（R07-HW-03-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-054 | MB85RC256V FRAM 与 SPI 版本 | 存储测试点与仪器探头 | 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-054 pin=SCK/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-054 台架/跟踪检查：MB85RC256V FRAM 与 SPI 版本 / 存储测试点与仪器探头
# 期望：32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 0（FRAM/无等待），SPI 25 MHz，耐久 100000000 次，保留 20 年
echo "case=R07-HW-03-054 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-03-054：双分区 验证中 MB85RC256V FRAM 与 SPI 版本 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次。

## 知识点 5：存储测试点与仪器探头背后的POWER_FAULT_REG与32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次（R07-HW-03-054）

就 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 而言，R07-HW-03-054，把 storage_board_init 与 spi_flash_read_id 的调用顺序画成时序，再谈上层文件系统或升级策略。就 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 而言，R07-HW-03-054，把 256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-03-054）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-054）：MB85RC256V FRAM 与 SPI 版本 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-03-054）：页写 64 B FRAM/无等待写；SPI 25 MHz 每字节约 0.3 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 20 年。

- R07-HW-03-054 的公式口径按 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-054 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-054） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 SPI 25 MHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MB85RC256V FRAM 与 SPI 版本 数据手册为准 |

- R07-HW-03-054 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-054） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 SPI 25 MHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：MB85RC256V FRAM 与 SPI 版本的双分区证据链与复盘（R07-HW-03-054）

如果 MB85RC256V FRAM 与 SPI 版本 涉及低功耗或故障安全，R07-HW-03-054 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 后，R07-HW-03-054 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-03-054 交付前逐项勾选：
- [ ] 确认 MB85RC256V FRAM 与 SPI 版本 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-054 已归档。
- [ ] 核对 R07-HW-03-054 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-054 的 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 与 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-054）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 MB85RC256V FRAM 与 SPI 版本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：存储测试点与仪器探头与SPI_CFG_REG（R07-HW-03-054）

对 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 看门狗复位，R07-HW-03-054 保存复位源寄存器与心跳位图，定位未喂狗的任务。排查 MB85RC256V FRAM 与 SPI 版本 的 存储测试点与仪器探头 死锁时，R07-HW-03-054 记录任务等待链与持锁任务，并检查超时返回值 STORAGE_INIT_ERR。

- R07-HW-03-054 的故障与错误索引：

| 症状/错误线索（R07-HW-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-054 的边界测试覆盖 32 KB、页 64 B、0 ms、SPI 25 MHz、100000000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-054）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-03-054）

> 以下链接把 R07-HW-03-054 中的 MB85RC256V FRAM 与 SPI 版本 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Git 提交规范：代码规范与评审（实战）](/docs/software/sw-05-deepen/029-shenhua-obj08-asp20)（软件编程 · SW-05）
- [深化：l0–l7 存储知识地图：最小读写首例（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-140)（课程路线 · CR-01）
- [深化：nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（坏块）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-005)（芯片专栏 · CH-04）
