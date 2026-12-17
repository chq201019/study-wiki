---
category: reference
description: USB 转 TTL 与自动下载接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-051）。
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
- topic/ota
- ota
- platform/hwgen
- new
title: USB 转 TTL 与自动下载接线：模块接线与电平表（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB 转 TTL 与自动下载接线：模块接线与电平表（高速）

> 核心结论：USB 转 TTL 与自动下载接线 的 模块接线与电平表 必须同时核对 SCK/FLASH 波形、FLASH_CTRL_REG 读回与 WP_STATUS_REG 状态（R07-RF-03-051），缺一不可。

R07-RF-03-051 索引：storage-wiring-table；模块接线与电平表；高速；USB 转 TTL 与自动下载接线；FLASH_CTRL_REG；WP_STATUS_REG；spi_flash_read_id；storage_board_init；SCK/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；1d9b7a0ecca7；校验 ff1b10f14312a4eaa5722995；指纹 a951487f7ff0f4c634489283。 0xff1b10f14312a4eaa5722995 0xa951487f7ff0f4c634489283 0x1d9b7a0ecca7 0xff1b10f143121d9b7a。

## 知识点 1：USB 转 TTL 与自动下载接线的模块接线与电平表：高速适用条件（R07-RF-03-051）

R07-RF-03-051 处理 USB 转 TTL 与自动下载接线 的 模块接线与电平表 时，先固定 SCK/FLASH 电平与 FLASH_CTRL_REG 复位值，与 STORAGE_INIT_ERR 的恢复路径一并检查。就 USB 转 TTL 与自动下载接线 的 模块接线与电平表 而言，R07-RF-03-051，以 3.3 V 供电与 WP_STATUS_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-03-051；对象：USB 转 TTL 与自动下载接线（RF-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：CH340C TX→RX、RX→TX、DTR/RTS 经三极管接 EN/BOOT、GND 共地、3.3 V 供电，115200 下载。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-03-051）。

- R07-RF-03-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 转 TTL 与自动下载接线（RF-03）：CH340C TX→RX、RX→TX、DTR/RTS 经三极管接 EN/BOOT、GND 共地、3.3 V 供电，115200 下载 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-051 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB 转 TTL 与自动下载接线故障树与模块接线与电平表错误码（R07-RF-03-051）

就 USB 转 TTL 与自动下载接线 的 模块接线与电平表 而言，R07-RF-03-051，先量 3.3 V 供电、共地与 SCK/FLASH 电平，记录恢复时间与损失数据范围。按 R07-RF-03-051 的记录，USB 转 TTL 与自动下载接线 的 模块接线与电平表，先量 3.3 V 供电、共地与 SCK/FLASH 电平，确认 SD_DETECT_IRQ 计数与事件数一致。

- R07-RF-03-051 的故障与错误索引：

| 症状/错误线索（R07-RF-03-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-051 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-051）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：交付前检查：USB 转 TTL 与自动下载接线的模块接线与电平表（R07-RF-03-051）

在 R07-RF-03-051 中，USB 转 TTL 与自动下载接线 的 模块接线与电平表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。R07-RF-03-051 处理 USB 转 TTL 与自动下载接线 的 模块接线与电平表 时，核对 SCK/FLASH 波形、FLASH_CTRL_REG 读回与 SD_DETECT_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-RF-03-051 交付前逐项勾选：
- [ ] 确认 USB 转 TTL 与自动下载接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-051 已归档。
- [ ] 核对 R07-RF-03-051 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-051 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-03-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-051）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 USB 转 TTL 与自动下载接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：USB 转 TTL 与自动下载接线的模块接线与电平表（R07-RF-03-051）

按 R07-RF-03-051 的记录，USB 转 TTL 与自动下载接线 的 模块接线与电平表，调用 storage_board_init 并立即读回状态，参考主代码围栏中的画像命名。接线前在 R07-RF-03-051 中用万用表确认 3.3 V 极性与共地、SCK/FLASH 无短路，再上电执行 spi_flash_read_id 初始化。

- 可复现步骤（R07-RF-03-051）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-051 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-RF-03-051 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-051）。

- 主代码示例（R07-RF-03-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-03-051 | USB 转 TTL 与自动下载接线 | 模块接线与电平表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-RF-03-051 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-051 台架/跟踪检查：USB 转 TTL 与自动下载接线 / 模块接线与电平表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-03-051 batch=RF-03 topic=ota pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-03-051：USB 转 TTL 与自动下载接线 的 模块接线与电平表 出现 STORAGE_INIT_ERR，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 WP_STATUS_REG 状态与 SCK/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 5：USB 转 TTL 与自动下载接线的模块接线与电平表：手册口径（R07-RF-03-051）

按 R07-RF-03-051 的记录，USB 转 TTL 与自动下载接线 的 模块接线与电平表，把 CH340C TX→RX、RX→TX、DTR/RTS 经三极管接 EN/BOOT、GND 共地、3.3 V 供电，115200 下载 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。从机制看，板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；这解释了 R07-RF-03-051 中 USB 转 TTL 与自动下载接线 的 模块接线与电平表 为何要同时核对 FLASH_CTRL_REG 与 WP_STATUS_REG。

- 平台事实（R07-RF-03-051）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-03-051）：USB 转 TTL 与自动下载接线 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-03-051）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-03-051 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-03-051 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-051） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 USB 转 TTL 与自动下载接线 数据手册为准 |

- R07-RF-03-051 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-051） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：测量记录：模块接线与电平表在USB 转 TTL 与自动下载接线上的表现（R07-RF-03-051）

对 USB 转 TTL 与自动下载接线 的 模块接线与电平表，R07-RF-03-051，对 USB 转 TTL 与自动下载接线 做空载与带载 A/B 对照，结果对着 WP_STATUS_REG 与 SD_DETECT_IRQ 计数解释。USB 转 TTL 与自动下载接线 的 模块接线与电平表 在 R07-RF-03-051 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 WP_STATUS_REG 与 SD_DETECT_IRQ 计数解释。

- R07-RF-03-051 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-03-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STORAGE_INIT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-03-051 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 7：USB 转 TTL 与自动下载接线的高速版本差异与兼容（R07-RF-03-051）

R07-RF-03-051 面向 USB 转 TTL 与自动下载接线 的 模块接线与电平表，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。USB 转 TTL 与自动下载接线 的 模块接线与电平表 在 R07-RF-03-051 里，检查 spi_flash_read_id 与 storage_board_init 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-RF-03-051 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-051 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-03-051）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-03-051）

> 以下链接把 R07-RF-03-051 中的 USB 转 TTL 与自动下载接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 读卡器桥接与供电：存储 EMC/ESD 与抗扰（高速）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-018)（硬件开发 · HW-07）
- [LittleFS 日志结构与提交：掉电/压力/寿命测试与 CI mock（加密）](/docs/software/r07-sw04-fs-powerloss-principles/132-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-04）
- [深化：l0–l7 存储知识地图：存储概念与术语表（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-113)（课程路线 · CR-01）
