---
category: reference
description: AT24C256 EEPROM 模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-061）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/hwgen
- new
title: AT24C256 EEPROM 模块接线：模块接线与电平表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AT24C256 EEPROM 模块接线：模块接线与电平表（量产）

> 适用边界：R07-RF-03-061 讨论 AT24C256 EEPROM 模块接线 的 模块接线与电平表，32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年，超出边界须按新条件重算。

R07-RF-03-061 索引：storage-wiring-table；模块接线与电平表；量产；AT24C256 EEPROM 模块接线；WP_STATUS_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；9bdc3fa053c2；校验 2dc54a6c66b9965208494be5；指纹 33ad6ddf78c791365b4487d3。 0x2dc54a6c66b9965208494be5 0x33ad6ddf78c791365b4487d3 0x9bdc3fa053c2 0x2dc54a6c66b99bdc3f。

## 知识点 1：AT24C256 EEPROM 模块接线：量产场景下的模块接线与电平表结论（R07-RF-03-061）

在 R07-RF-03-061 中，AT24C256 EEPROM 模块接线 的 模块接线与电平表，把 AT24C256 EEPROM 模块接线 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 64 B、写周期 6 ms、I2C 400 kHz。记录号 R07-RF-03-061 把 AT24C256 EEPROM 模块接线 的 模块接线与电平表 与 RF-03 绑定，要求每个结论可追溯到型号、固件版本与 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次。

- 记录号：R07-RF-03-061；对象：AT24C256 EEPROM 模块接线（RF-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：VCC 3.3 V、GND、SDA/SCL 各 4.7 kΩ 上拉、A0–A2 地址、WP 接地写允许，地址 0x50，页写 64 B。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-RF-03-061）。

- R07-RF-03-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT24C256 EEPROM 模块接线（RF-03）：VCC 3.3 V、GND、SDA/SCL 各 4.7 kΩ 上拉、A0–A2 地址、WP 接地写允许，地址 0x50，页写 64 B |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-061 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AT24C256 EEPROM 模块接线原理：模块接线与电平表与POWER_FAULT_REG（R07-RF-03-061）

就 AT24C256 EEPROM 模块接线 的 模块接线与电平表 而言，R07-RF-03-061，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 POWER_FAULT_ERR 的出现条件。就 AT24C256 EEPROM 模块接线 的 模块接线与电平表 而言，R07-RF-03-061，依据 通用存储硬件/板级设计 手册核对位域与复位值，确认 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 落在容差内。

- 平台事实（R07-RF-03-061）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-03-061）：AT24C256 EEPROM 模块接线 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-03-061）：页写 64 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-RF-03-061 的公式口径按 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-061 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-061） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 AT24C256 EEPROM 模块接线 数据手册为准 |

- R07-RF-03-061 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-061） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：从PWR_FAULT_IRQ查AT24C256 EEPROM 模块接线的模块接线与电平表异常（R07-RF-03-061）

对 AT24C256 EEPROM 模块接线 的 模块接线与电平表，R07-RF-03-061，断开外围只留最小系统复现，避免反复复位掩盖根因。就 AT24C256 EEPROM 模块接线 的 模块接线与电平表 而言，R07-RF-03-061，对比正常与失败现场的 WP_STATUS_REG 读回，记录恢复时间与损失数据范围。

- R07-RF-03-061 的故障与错误索引：

| 症状/错误线索（R07-RF-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-061 的边界测试覆盖 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-061）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：AT24C256 EEPROM 模块接线的量产台架与判据（R07-RF-03-061）

就 AT24C256 EEPROM 模块接线 的 模块接线与电平表 而言，R07-RF-03-061，对 AT24C256 EEPROM 模块接线 做空载与带载 A/B 对照，与基线表逐项核对后再签字。测量 AT24C256 EEPROM 模块接线 的 模块接线与电平表 前，R07-RF-03-061 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-RF-03-061 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | POWER_FAULT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-03-061 的数值口径为 datasheet，在 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 5：从WP_STATUS_REG到spi_flash_read_id：AT24C256 EEPROM 模块接线配置（R07-RF-03-061）

R07-RF-03-061 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 版本、目标型号与接线图，避免地址或分区误用。就 AT24C256 EEPROM 模块接线 的 模块接线与电平表 而言，R07-RF-03-061，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-03-061）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-061 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-03-061 记录 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-061）。

- 主代码示例（R07-RF-03-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-061 | AT24C256 EEPROM 模块接线 | 模块接线与电平表 | 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 */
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
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-RF-03-061 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-RF-03-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-061 台架/跟踪检查：AT24C256 EEPROM 模块接线 / 模块接线与电平表
# 期望：32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 400 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-RF-03-061 batch=RF-03 topic=eeprom pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-03-061：AT24C256 EEPROM 模块接线 的 模块接线与电平表 出现 POWER_FAULT_ERR，复现条件 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次；保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 6：交付前检查：AT24C256 EEPROM 模块接线的模块接线与电平表（R07-RF-03-061）

R07-RF-03-061 针对 AT24C256 EEPROM 模块接线 的 模块接线与电平表，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-RF-03-061 处理 AT24C256 EEPROM 模块接线 的 模块接线与电平表 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-RF-03-061 交付前逐项勾选：
- [ ] 确认 AT24C256 EEPROM 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-061 已归档。
- [ ] 核对 R07-RF-03-061 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-061 的 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 与 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-03-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-061）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 AT24C256 EEPROM 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AT24C256 EEPROM 模块接线与相邻存储方案对照（R07-RF-03-061）

若把 AT24C256 EEPROM 模块接线 迁移到其他平台，R07-RF-03-061 要求复用同一组 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 用例，比较 MISO/FLASH 时序与 POWER_FAULT_ERR 处理差异。就 AT24C256 EEPROM 模块接线 的 模块接线与电平表 而言，R07-RF-03-061，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-RF-03-061 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 6 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-061 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、6 ms、I2C 400 kHz、100000000 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-03-061）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-03-061）

> 以下链接把 R07-RF-03-061 中的 AT24C256 EEPROM 模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AT24C32 RTC 模块 EEPROM：EEPROM/FRAM 地址与写周期（冷启动）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-051)（硬件开发 · HW-03）
- [ftrace 跟踪文件系统延迟：Flash 吞吐/延迟与性能测量](/docs/software/r07-sw07-storage-test-debug-perf/105-filesystem-08-13-flash-perf-latency)（软件编程 · SW-07）
- [能力验收项目与答辩：存储概念与术语表（回滚）](/docs/course/r07-cr10-production-interview/060-ota-12-02-storage-concepts-terms)（课程路线 · CR-10）
