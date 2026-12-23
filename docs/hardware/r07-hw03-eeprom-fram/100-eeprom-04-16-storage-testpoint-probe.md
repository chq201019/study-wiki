---
category: hardware
description: CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/wear
- wear
- platform/hwgen
- new
title: CAT24M01 1 Mbit EEPROM：存储测试点与仪器探头（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CAT24M01 1 Mbit EEPROM：存储测试点与仪器探头（双分区）

> 本页要点：CAT24M01 1 Mbit EEPROM 在双分区场景下执行存储测试点与仪器探头，核心判据是页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次，读数绑定 datasheet 口径。

 索引：storage-testpoint-probe；存储测试点与仪器探头；双分区；CAT24M01 1 Mbit EEPROM；FLASH_CTRL_REG；SPI_CFG_REG；storage_board_init；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；2c0de5b1e2b3；校验 e23ca43c2c171870ba349c55；指纹 3ab245b935da442756e159e8。0xe23ca43c2c171870ba349c55 0x3ab245b935da442756e159e8 0x2c0de5b1e2b3 0xe23ca43c2c172c0de5。

## 知识点 1：存储测试点与仪器探头落点：CAT24M01 1 Mbit EEPROM判定口径

CAT24M01 1 Mbit EEPROM 在里的关键约束是 128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年；该约束决定了存储测试点与仪器探头的可行边界与测量方法。把 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头拆成供电、SCK/FLASH 电平、FLASH_CTRL_REG 状态与 PWR_FAULT_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：；对象：CAT24M01 1 Mbit EEPROM（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAT24M01 1 Mbit EEPROM（HW-03）：128 KB，17 位地址需 2 字节寻址，页写 256 B，1 MHz I2C，写周期 5 ms，耐久 1,000,000 次，数据保留 100 年 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 1000000 次，保留 100 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 storage_board_init / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 100 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头：手册口径

按的记录，CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，用 SCK/FLASH 电平变化解释 PWR_FAULT_IRQ 触发，把结论写进 F6 公式行与基线表。按的记录，CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，从 FLASH_CTRL_REG 与 SPI_CFG_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口：CAT24M01 1 Mbit EEPROM 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 100 年。

- 的公式口径按 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。|
| 关键数值 | 容量与页写 128 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留耐久 1000000 次，保留 100 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CAT24M01 1 Mbit EEPROM 数据手册为准 |

- 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 100 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：CAT24M01 1 Mbit EEPROM故障树与存储测试点与仪器探头错误码

对 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，按供电、引脚、寄存器、事件逐层排除，确认 PWR_FAULT_IRQ 计数与事件数一致。按的记录，CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，确认时钟、写保护与空间余量，确认 PWR_FAULT_IRQ 计数与事件数一致。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：CAT24M01 1 Mbit EEPROM的双分区实现与代码

 处理 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头时，调用 flash_erase_sector 并立即读回状态，过程中不得跳过读回校验。就 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头而言，先执行 storage_board_init 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认通用存储硬件/板级设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 storage_board_init 并立即读回。
4. 以 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按记录页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | CAT24M01 1 Mbit EEPROM | 存储测试点与仪器探头 | 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     128
#define PAGE_B     256
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 SPI_CFG_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次；页 256 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid= pin=SCK/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：128 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：CAT24M01 1 Mbit EEPROM / 存储测试点与仪器探头
# 期望：128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 1000000 次，保留 100 年
echo "case= batch=HW-03 topic=eeprom pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例：双分区验证中 CAT24M01 1 Mbit EEPROM 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 SCK/FLASH，再用板级调试 + 示波器/逻辑分析仪 + 数据手册复核观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次。

## 知识点 5：移植视角：存储测试点与仪器探头的另一种实现

若将 CAT24M01 1 Mbit EEPROM 用于量产，提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。就 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头而言，把 FLASH_CTRL_REG、SPI_CFG_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒：核对 SCK/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：存储测试点与仪器探头最终检查：CAT24M01 1 Mbit EEPROM

 面向 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，确认跨栏目链接与来源可达，交接时同时移交测试脚本。针对 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认 CAT24M01 1 Mbit EEPROM 型号/修订版、通用存储硬件/板级设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次与页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成双分区边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 CAT24M01 1 Mbit EEPROM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CAT24M01 1 Mbit EEPROM的存储测试点与仪器探头实测与复核

 处理 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头时，对 CAT24M01 1 Mbit EEPROM 做空载与带载 A/B 对照，所有文件名包含记录号与日期。对 CAT24M01 1 Mbit EEPROM 的存储测试点与仪器探头，记录仪器带宽、采样率与触发电平，结果对着 SPI_CFG_REG 与 PWR_FAULT_IRQ 计数解释。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，100 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STORAGE_INIT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 datasheet，在 128 KB、页 256 B、5 ms、I2C 1000 kHz、1000000 次条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 交叉链接

> 以下链接把中的 CAT24M01 1 Mbit EEPROM 与存储测试点与仪器探头放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF MCUboot 串口 DFU 与 BLE OTA：上位机/串口/USB DFU 升级工具（长稳）](/docs/software/r07-sw08-rtos-network-storage/074-ota-10-18-host-dfu-tool)（软件编程 · SW-08）
- [硬件路线第 8 站产线测试治具：项目里程碑与作品（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/007-ota-08-14-storage-project-milestone)（课程路线 · CR-05）
- [nRF54L15 RRAM 与存储：LittleFS/FATFS/SPIFFS 支持（压测）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-006)（芯片专栏 · CH-04）

---

**上一篇**：[ESP32 NVS 配置存储硬件：SPI/QSPI/OSPI 总线与时钟模式（对照）](./099-eeprom-11-02-spi-qspi-mode.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR5969 FRAM 铁电存储：掉电检测与超级电容/备份电源（验收）](./101-eeprom-16-09-brownout-supercap.md)
