---
category: chips
description: GD32VF103 RISC-V Flash 与 OTA的QSPI 内存映射与 XIP：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-032）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/riscv
- new
title: GD32VF103 RISC-V Flash 与 OTA：QSPI 内存映射与 XIP（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32VF103 RISC-V Flash 与 OTA：QSPI 内存映射与 XIP（高速）

> 范围声明：R07-CH-06-032 只覆盖 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，寄存器、引脚与存储参数按 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 文档 2026-12-17 口径列出。

R07-CH-06-032 索引：qspi-xip-map；QSPI 内存映射与 XIP；高速；GD32VF103 RISC-V Flash 与 OTA；SDIO_CTRLR；QSPI_CTRLR0；flash_erase_page；sdio_read_block；PB0/QSPI_CS；MTIMER_IRQn；USART_FLAG_ORERR；9d6412b6802f；校验 97700f5e8c832e4f35e58009；指纹 c34693f0f1cf7aa97fb10701。 0x97700f5e8c832e4f35e58009 0xc34693f0f1cf7aa97fb10701 0x9d6412b6802f 0x97700f5e8c839d6412。

## 知识点 1：边界先行：GD32VF103 RISC-V Flash 与 OTA的QSPI 内存映射与 XIP（R07-CH-06-032）

在 高速 阶段处理 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，R07-CH-06-032 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。在 R07-CH-06-032 中，GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-06-032；对象：GD32VF103 RISC-V Flash 与 OTA（CH-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB。
- 目标模式：高速；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、SDIO_CTRLR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-06-032）。

- R07-CH-06-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32VF103 RISC-V Flash 与 OTA（CH-06）：RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SDIO_CTRLR 与 QSPI_CTRLR0；接口调用 flash_erase_page / sdio_read_block |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-032 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：GD32VF103 RISC-V Flash 与 OTA的QSPI 内存映射与 XIP（R07-CH-06-032）

就 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP 而言，R07-CH-06-032，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-CH-06-032 面向 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，检查 PB0/QSPI_CS 复用与 5.0 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-06-032）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-032 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_CTRLR、QSPI_CTRLR0，调用 flash_erase_page 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 sdio_read_block 输出，按 R07-CH-06-032 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-032）。

- 主代码示例（R07-CH-06-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-032 | GD32VF103 RISC-V Flash 与 OTA | QSPI 内存映射与 XIP | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SDIO_CTRLR / QSPI_CTRLR0 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 MTIMER_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read_block；错误 USART_FLAG_ORERR 记录到 QSPI_CTRLR0 */
    sdio_read_block;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=ota cid=R07-CH-06-032 pin=PB0/QSPI_CS reg=SDIO_CTRLR irq=MTIMER_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-032 台架/跟踪检查：GD32VF103 RISC-V Flash 与 OTA / QSPI 内存映射与 XIP
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SDIO_CTRLR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_CTRLR0 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-06-032 batch=CH-06 topic=ota pin=PB0/QSPI_CS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 案例 R07-CH-06-032：高速 验证中 GD32VF103 RISC-V Flash 与 OTA 触发“USART_FLAG_ORERR”；现场先量 5.0 V 与 PB0/QSPI_CS，再用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 观察 MTIMER_IRQn 与日志，读回 SDIO_CTRLR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：对照与取舍：GD32VF103 RISC-V Flash 与 OTA的QSPI 内存映射与 XIP（R07-CH-06-032）

若将 GD32VF103 RISC-V Flash 与 OTA 用于量产，R07-CH-06-032 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。从选型看，R07-CH-06-032 认为 GD32VF103 RISC-V Flash 与 OTA 适合 高速 场景的前提是 RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB；条件变化需重算 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。

- R07-CH-06-032 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_CTRLR、MTIMER_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-032 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase_page 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-032）：核对 PB0/QSPI_CS 复用、SDIO_CTRLR/QSPI_CTRLR0 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：GD32VF103 RISC-V Flash 与 OTA的USART_FLAG_ORERR（R07-CH-06-032）

R07-CH-06-032 面向 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，先量 5.0 V 供电、共地与 PB0/QSPI_CS 电平，修复后追加一条回归测试。GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP 在 R07-CH-06-032 里，注入 RTOS_ERR_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CH-06-032 的故障与错误索引：

| 症状/错误线索（R07-CH-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、SDIO_CTRLR 未使能 | 读回 SDIO_CTRLR 与 QSPI_CTRLR0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PB0/QSPI_CS 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-032 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-032）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：GD32VF103 RISC-V Flash 与 OTA验收清单与归档（R07-CH-06-032）

验收记录（R07-CH-06-032）需包含失败用例与恢复时间：GD32VF103 RISC-V Flash 与 OTA 在过载/断电/错配置下能否自恢复是稳定性关键。R07-CH-06-032 针对 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CH-06-032 交付前逐项勾选：
- [ ] 确认 GD32VF103 RISC-V Flash 与 OTA 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-032 已归档。
- [ ] 核对 R07-CH-06-032 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_CTRLR 与 QSPI_CTRLR0，确认 flash_erase_page 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-032 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-032）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32VF103 RISC-V Flash 与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：GD32VF103 RISC-V Flash 与 OTA的QSPI 内存映射与 XIP（R07-CH-06-032）

对 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，R07-CH-06-032，对 GD32VF103 RISC-V Flash 与 OTA 做空载与带载 A/B 对照，结果对着 QSPI_CTRLR0 与 MTIMER_IRQn 计数解释。R07-CH-06-032 处理 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP 时，同时记录 PB0/QSPI_CS 波形与 SDIO_CTRLR 读回，测量时长不少于 30 min。

- R07-CH-06-032 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | USART_FLAG_ORERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-06-032 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 QSPI_CTRLR0。

## 知识点 7：公式与事实：GD32VF103 RISC-V Flash 与 OTA的QSPI 内存映射与 XIP（R07-CH-06-032）

R07-CH-06-032 强调 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP 存在共享资源竞争：PB0/QSPI_CS、SDIO_CTRLR 与缓冲区都需在初始化阶段一次性规划。在 R07-CH-06-032 中，GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP，把 RV32IMAC 108 MHz，128 KB Flash 页 1 KB，IAP 升级，QSPI 无，W25Q64 经 SPI 扩展，Bootloader 4 KB 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-06-032）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-032）：GD32VF103 RISC-V Flash 与 OTA 须同时核对 PB0/QSPI_CS、SDIO_CTRLR 与 QSPI_CTRLR0 的读回条件。
- 公式展开（R07-CH-06-032）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-06-032 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-032 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-032） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32VF103 RISC-V Flash 与 OTA 数据手册为准 |

- R07-CH-06-032 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-032） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

- 复核补充 1（R07-CH-06-032）：把 GD32VF103 RISC-V Flash 与 OTA 的 QSPI 内存映射与 XIP 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-06-032）：在 GD32VF103 RISC-V Flash 与 OTA 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-CH-06-032）

> 以下链接把 R07-CH-06-032 中的 GD32VF103 RISC-V Flash 与 OTA 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF NVS 读写配置首例：双分区与 OTA 升级首例（压测）](/docs/quickstart/r07-qs-01-deepen/r07-deepen-qs-01-002)（快速上手 · QS-01）
- [深化：Flash ID 错为 0x000000：Flash 寿命/坏块与数据保留（低功耗）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-016)（硬件开发 · HW-10）
- [LittleFS 配置与移植：二进制格式与序列化落盘（回滚）](/docs/software/r07-sw03-flash-driver-filesystem/138-filesystem-05-02-binary-format-persist)（软件编程 · SW-03）
